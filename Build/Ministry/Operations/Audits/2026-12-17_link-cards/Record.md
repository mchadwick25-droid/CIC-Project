# Record: the twelve LINK items on the tree (2026-12-17)

Rulings: Mark, 2026-12-17, "Yes" (option A, eight items) and "Follow the sources and your recommendations" (option B, all twelve). Census release 66 to 67, dated 2026-12-17; `meta.license.credit` matches. Nothing is committed. No model call, no paid service, no recording.

## What changed, per item

| Item | Where | What |
|---|---|---|
| E-49 (1937 half) | IX.47 the-catholic-church-pius-x-to-the-council | Period "1937", two credited lines from the Holy See's English text of Mit brennender Sorge (the 1933 treaty in the Pope's own account; the passage on race and the State). The 1941 half (Galen) is the ENTER half and is not touched. |
| E-50 | IX.52 the-anglican-communion-twentieth-century | Period "1944", one line from Hansard (House of Lords, 9 February 1944). Hansard names the office only, "the Bishop of Chichester"; the card's note says that reading him as Bishop Bell rests on his holding that see. |
| E-58 | IX.52 | Period "1993", one line from the enacted Priests (Ordination of Women) Measure 1993. See "Items to look at" on the host. |
| E-57 | IX.23 the-post-vatican-ii-parish-world | Period "1968", one line from the Holy See's text of Humanae vitae. |
| E-62 | IX.43 the-black-church-in-the-twentieth-century | Period "1956", one line from the King Institute's edition of King's address at Holt Street Baptist Church, dated by the editors "November 14, 1956 ?". |
| E-59 | new map story `abuse-reports-ireland` | The Murphy Report overview (read in a mirror) and Benedict XVI's letter of 19 March 2010. The American reports of 2002 and the Ryan report are named in the caveat as not sourced. |
| E-83 | new map story `presbyterian-church-in-taiwan-speaks` | The church's three statements of 1971, 1975 and 1977, read in Chinese on its own site. |
| E-84 | new map story `chambesy-agreed-statement-1990` | The Second Agreed Statement, read on the Syriac Orthodox Patriarchate's Department of Syriac Studies site. |
| E-30 | IX.62 latin-american-catholicism-twentieth-century | `Contested_Claims.json` first (REMHI's "certain genocidal characteristics", four sides, nothing settled). Then a period "1998" with two lines (Gerardi's murder; the genocide passage marked Contested) and one entry in `uncertain`. |
| E-06 | new row IX.74 catholics-under-communism-in-central-europe | Minimal row; timeline: Pius XII's letter of 2 January 1949; Vlček on 13-14 April 1950 (Czechoslovakia) and 8 June 1950 (Hungary). Yugoslav leg: no line (see below). |
| E-08 | new row IX.75 vietnamese-catholicism-after-1906 | Minimal row, no timeline (no source opened for it). Edge VIII.60 `continued as` IX.75; `continuesAs` on VIII.60. |
| E-34 | new row IX.76 maronite-church-after-1906 | Minimal row; timeline: Hoyek's letter to Clemenceau (1919) and the synod's three rounds (2003-06). Edge VIII.55 `continued as` IX.76; `continuesAs` on VIII.55. Melkites after 1911 named in the row's text, no edge (reason in `Placements.md`). |

Edges added: 2 (`vietnamese-catholicism-1815-1906--vietnamese-catholicism-after-1906`, `maronite-church-1815-1906--maronite-church-after-1906`), both Inferential-Thin. Totals: 631 movements, 738 edges, 60 + 3 = 63 map stories.

## How a movement card carries these lines

A tradition card takes `timeline` directly on the entry (periods, each with lines `when`, `text`, `reference`, `note`, `confidence`), as the post-apostolic house church does; the Kimbangu line is on a river card with the same line shape. The validator makes every card field optional on its own, so no other card field was needed and none was invented. Timeline `reference` is shown as text (the address is written in it, as on the Kimbangu line). It is not a clickable link on the map or the tree page. The three gap stories are different: their `sources` carry `url` and `accessed`, and the map shows each work as a link.

## No recording

`cft-website/index.html`, `openPanelStory`, drew the player for every story with text, whether or not `audio/stories/<id>.mp3` existed. There was no hiding on a missing file. Change: a constant `STORIES_WITHOUT_RECORDING` (a set of the three new story ids) sits above `openPanelStory`. A story in it opens its text on the card ("Read the story") and no player. Every other story is unchanged, and the old line (player call) is kept inside the same expression. A test in `Build/tools/generate_tree_pages.test.mjs` fails if a story has no mp3 and is not in the set, or has an mp3 and is in the set, or the set names an id not in the census. When a recording is made, the id leaves the set. This does not fix Open-Gaps 544 (no fingerprint for map-story recordings); it only keeps a story with no recording from showing a dead player.

## Brief Engine skip: finding

There is no mechanism to mark an item for the engine to skip, and none is needed to keep these items out of its way. The engine does not pick work from the census. A coordinator is sent a subject and its folder by Mark (`Engine/steps/thread.md`); `checks/tally.py --waiting` reads the handovers' "Told elsewhere" rows; `tools/list_story_status.py` lists only people and major councils. A new tradition row with an empty `longDescription` and a map story are in none of those lists. Nothing was marked. The coordinator logs the open gaps (suggested lines below).

## Checks

- `node tools/validate-census.mjs --base <main census> --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: 0 errors, 4 warnings (the four existing shortName warnings).
- `python -m engine.m1.profile_readability --census`: 1199 graded, 0 new failing, 0 stale.
- `python tools/check_card_containment.py`: 0 hits.
- `node --test Build/tools/generate_tree_pages.test.mjs`: 68 pass, 0 fail (67 existing plus the new one).
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0 (the census lines it prints are the existing waivers and the `accessed` dates, kept).
- Regenerated: `generate_tree_pages.mjs` (631 pages), `engine.m6.cli atlas-sync`, `cic/engine/corpus_coverage.py`. `engine/m6/tests` 63 pass.

## Items to look at

1. E-58 rests on a host that refuses a plain automated request. legislation.gov.uk returned an empty bot-check answer (HTTP 202) to a command-line request. The page was read through the session's web fetch tool, which returned the date line, the long title and section 1 as quoted in `Lines.md`. If that does not count as a re-check, drop the E-58 period from IX.52.
2. E-50: the speaker is "the Bishop of Chichester" in Hansard. The line says so and does not name Bell as a fact.
3. E-62: the address read is the one of November 1956 (dated with a query by the editors), not the mass meeting of 5 December 1955 the pack names. The line says what the page says and that the start in 1955 is not in it.
4. E-59: the American reports of 2002 have no source opened, so the story does not tell them. The Murphy chapter was read in a mirror because the government page refused; the story's source note says so. The story's `year` is 2009 (map placement), taken from the mirror's address; the chapter itself prints no publication date.
5. E-06: no line on the Yugoslav leg, Stepinac or Tiso. The pack requires a contested_claim record before any sentence, and the other side's sources are not opened.
6. E-08: no timeline. Only the one study (Keith, 2012) is named, not reopened.
7. E-30: the genocide line is marked Contested and shows the report's wording, with the four sides in `Contested_Claims.json`. No later report, court ruling or study was opened.
8. Lanes for the stories: Chambésy is on lane 3 (Greek East & Orthodoxy, the Ecumenical Patriarchate's centre hosted the meeting); the Taiwan story is on lane 6; Ireland on lane 5. Year for the Taiwan story is 1971 (first statement).
9. Translations: the Chinese (E-83), Latin (E-06), Czech (E-06), French (E-34) and Spanish (E-30) passages are rendered by us in plain English. Each line's note, or the story's caveat, says so.

## Suggested open-gap lines for the coordinator

- No recording for the three new map stories (`abuse-reports-ireland`, `presbyterian-church-in-taiwan-speaks`, `chambesy-agreed-statement-1990`) and no brief for the five cards, the three rows or the Gerardi lines, until a text the engine can check is held. Owner: the story coordinator.
- The Yugoslav leg of IX.74 has no line: build the Stepinac and Tiso contested_claim records first.
- IX.75 has no source opened for the Catholic Church in Vietnam after 1906; its one edge rests on Keith (2012), not reopened.
- The American reports of 2002 (E-126) and the Ryan and Ferns reports have no source opened.
- The Melkites after 1911 are named in IX.76 and have no edge; Q11 (a) leaves this to Mark.
- Timeline references show an address as text, not a link, on the map and the tree page. A clickable reference needs a change to the generator and the map.

## Round 1 changes (after `Review_Round1.md`)

- B1, IX.74: the 1950 headline now reads "Raids on the religious orders in Czechoslovakia and Hungary". The row's `why` says that in 1950, Vlček writes, raids on monasteries and convents removed monks and nuns in Czechoslovakia and Hungary. The teaser says "raids on the religious orders". No "closed", no "governments".
- B2: the `livingEvidence.basis` clauses on VIII.55 and VIII.60 that said the tree has no entry after 1906 now say the tree carries it on in The Maronite Church After 1906 and in Vietnamese Catholicism After 1906. Nothing else on either row changed. VIII.52's clause is kept.
- M2: the Gerardi `uncertain` entry now reads "General Ríos Montt", with "Amnesty International (1987)".
- M3: the King line now ends "once the Supreme Court's mandate was turned over to the federal district court".
- M4: the Hansard line says "Hansard is the record of debates in Parliament". The note now reads: "Hansard names the office, not the man. George Bell was Bishop of Chichester at the time, so the speaker is taken to be him; the record itself does not name him."
- M5: the second Gerardi line has `when` "1998". Its reference says vol. 4 (1999 reprint), and its note says the passage was read in the reprint of 1999 and the first edition was presented in April 1998.
- M6: the Murphy source note says the chapter prints no date and the year 2009 rests on the mirror's web address, which files the report under 26 November 2009.
- M7: the Ireland story's first sentence says "complaints of child sexual abuse against clerics".
- M8: the Taiwan story's `relationsSummary` now says "two other East Asian traditions". The validator bars the word "entries" in a story's connection line, so "traditions" is used.
- M9: `Contested_Claims.json` has a `scope` line: all four sides come from the one REMHI report; no other source for or against the word has been opened.
- `Lines.md` regenerated; the Chinese rights phrase reads "所賜予", as the page has it, in both the audit file and the story's source list.
- Not changed, as directed: the two edges stay Inferential-Thin (M1 for Mark); no edge or text added for VIII.52 (M10).
- Regenerated and re-run: generate_tree_pages (631 pages), atlas-sync, corpus_coverage; validator 0 errors; readability 0 new failing; tree test 68 pass; card containment and live-commentary checks run clean.
