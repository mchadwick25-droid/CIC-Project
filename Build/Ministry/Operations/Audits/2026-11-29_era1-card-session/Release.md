# Release: era 1 card session, eight cards (2026-11-29)

Branch `claude/cft-era1-cards-layout`. Nothing committed or pushed. Stories: Irenaeus of Lyon, Hermas, Pliny the Younger, Marcion of Pontus, Polycrates of Ephesus, Dionysius of Alexandria, Novatian, the Roman church in the third century.

## What changed

- **Census** (`cic-website/data/world-census.json`): the eight cards are in, each with its timeline. The entry fields the final checks passed are applied (`shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` with `secondReading`, `legacy`, `modernWorks`, and `dates`, `teaser`, `why` where a check worded them). The briefs were not touched.
- **`tools/quote_renderings.json`:** 29 listings repointed at the eight `Final_Check.md` files.
- **Rebuilt pages:** the eight story pages in `cft-website/tree/`, the index (`cft-website/index.html`), and `post-apostolic-house-church`, whose dates changed.
- **Open-Gaps** (`Build/Ministry/Features/Church-Family-Tree/Open-Gaps.md`): entries 468 to 477. 468 is the Roman church held sentence; 469 is the two settled-brief points (Pliny, Dionysius); 470 to 477 are one "items left open at release" entry per story.
- **Ledger:** none of the eight stories was listed in `Earlier-Approved.yaml` (it holds only its header), so nothing was removed. `python tools/list_story_status.py --write` ran and changed nothing.

## Judgment calls

1. **Irenaeus references.** Two timeline references read "World census, ...; cic-website/data/world-census.json lines entry <slug>" and tripped `check_live_commentary` (record-slug). The orchestrator rewrote them to the form already live on the Valentinian card ("World census, <entry>, cic-website/data/world-census.json, legacy" and "..., longDescription and legacy"), in the card and in the census. A wording fix, for Mark to see.
2. **Two test fixtures** used the Roman church as an entry with none of the new fields: `Build/tools/generate_tree_pages.test.mjs` line 613 and `tools/tests/validate_census_card_layout.test.mjs` line 45. Both now point at `donatism`.
3. **24 other tree pages** gained only an audio-narration block on rebuild (drift already on `main`). They were reverted, to keep the pull request to the eight stories.
4. **Quotations under six words** carry "checked at card" with no `secondReading`. The Roman church quotations are not listed in `quote_renderings.json`, because the entry has no `sources`.

## Checks

As the earlier hand reported them, except the open-gaps line, which was re-run here.

| Check | Result |
|---|---|
| `validate-census.mjs` (atlas, tree, census) | 0 errors, 4 warnings |
| `validate_census_*.test.mjs` | 124 of 124 |
| `atlas-check` and `atlas-check --edges-only` | pass |
| `build_tree_site.mjs` | pass |
| `cic-worker/worker.test.mjs` and `generate_tree_pages.test.mjs` | 89 of 89 |
| `check_open_gaps_numbers.py` (re-run after entries 468-477) | pass, exit 0, no repeated numbers |
| `check_spelling.py --enforce --base origin/main` | 0 |
| `check_standard_lock.py --base origin/main` | pass |
| `profile_readability` on each brief | pass, all eight |
| `check_live_commentary.py --base origin/main --enforce` | exit 0 after the reference fix |
| `check_tree_overlap` | not run (no new briefs) |

## Timeline checks and final checks

Timeline check counts are each `Timeline_Check.md`'s counts line. Quote counts and card changes are each `Final_Check.md`'s. Every verdict was FIX, settled by exact changes, none needing Mark.

| Story | Lines checked / held / not held | Headlines checked / held | Card findings | Final check: quotes | Final check: card changes |
|---|---|---|---|---|---|
| Irenaeus of Lyon | 56 / 53 / 3 | 8 / 7 | 2 | SAME 5, MINOR 1, MEANING 0 | C1 to C4 on the card; E1 `why`, E2 `modernWorks` on the entry |
| Hermas | 57 / 52 / 5 | 9 / 9 | 2 | SAME 2, MINOR 1, MEANING 0 | A (`uncertain[2]`), B (new `uncertain` item) |
| Pliny the Younger | 31 / 24 / 7 | 9 / 8 | 3 | SAME 7 (5 blind, 2 at card), MINOR 0, MEANING 0 | one timeline line (Prosper, text and reference); `modernWorks` on the entry |
| Marcion of Pontus | 47 / 44 / 3 | 7 / 7 | 5 | SAME 5, MINOR 1, MEANING 0 | one (the Euxine line) |
| Polycrates of Ephesus | 45 / 39 / 6 | 11 / 10 | 3 | SAME 2, MINOR 0, MEANING 0 | C1, C2 |
| Dionysius of Alexandria | 56 / 47 / 9 | 14 / 13 | 3 | SAME 1, MINOR 2, MEANING 0 | one (`keyWorks[1].about`) |
| Novatian | 54 / 45 / 9 | 9 / 9 | 5 | SAME 3, MINOR 1, MEANING 0 | three (`uncertain[14]`, `quotationOriginals[3]`, a Greek file in `sources.about`) |
| Roman church, third century | 77 / 72 / 5 | 8 / 5 | 3 | SAME 2, MINOR 1, MEANING 0 | C1 to C4 on the card; C5 `dates` on the entry |

Each story's `Card_Edits.md` records which timeline-check changes and final-check changes were applied word for word. None was left unapplied except the one Marcion `uncertain` line whose corrected wording the card already had.

## Mark's rulings

- "release them" (2026-11-29), on the plan "a" and "card session first" (his words at the start of the session, in this folder's `README.md`). They live in this session only: this folder's `README.md` and this file. No kit line changed.

## What is not done

- The Roman church sentence "That is the answer the Western church kept." stays in the live `legacy`: Mark's call by named change order (Open-Gaps 468).
- The settled Pliny brief's credit to McGiffert and the settled Dionysius brief's "about 263": Mark's call (Open-Gaps 469). The briefs are untouched.
- Entry dates and map years: where a check worded a change it is applied; the rest, and the map years `start` and `end`, are Mark's calls, listed in Open-Gaps 470 to 477.
- Recording: not touched. Any recording that reads the old text is not replaced.
- Pull request: not opened. Church in Conversation and its `live` branch are not touched.

## Cost

The session record's `total_cost_usd` is not exposed to the orchestrator, so no dollar figure is given here. Each hand's subagent token count, as its completion notice reported it (cached reads included, a measure of work, not a bill):

| Hands | Count | Tokens each | Total |
|---|---|---|---|
| Card writers (Sonnet) | 8 | 187,814, 180,592, 188,560, 278,688, 266,050, 243,521, 255,509, 323,769 | 1,924,503 |
| Timeline checks (Opus) | 8 | 198,448, 230,969, 170,698, 180,403, 194,340, 212,063, 205,638, 225,780 | 1,618,339 |
| Timeline-check apply hands (Sonnet) | 8 | 76,562, 70,871, 85,905, 78,937, 77,226, 79,450, 78,519, 79,400 | 626,870 |
| Final checks (Opus) | 8 | 142,503, 151,165, 161,803, 184,003, 149,144, 165,242, 184,053, 193,490 | 1,331,403 |
| Final-check apply hands (Sonnet) | 8 | 78,245, 80,961, 78,019, 81,055, 82,085, 81,825, 81,112, 80,355 | 643,657 |
| Page-data hand (Sonnet) | 1 | 103,555 | 103,555 |
| Release hands (Sonnet): finish census and checks, then ledger/Open-Gaps/Release.md (the first release hand was stopped and reported none) | 2 | 177,503, 134,836 | 312,339 |

All hands together: 6,560,666 tokens. The orchestrator thread's own tokens and the stopped release hand's are not counted. Fill in dollars from the session record when it is available.
