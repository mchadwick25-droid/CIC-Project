# Release: The Church of Antioch in the Third Century

Mark: "yes, keep all three as slated" (slate, 2026-11-28); "follow your recomondations" (hearts page, 2026-11-28); "ok release them" (2026-11-29); "put them in the same merge with anything else that is waiting" (2026-11-29).

## What changed

- **Census** (`movements` entry `antiochene-church-third-century`, a tradition with no `card`): `longDescription` (the brief, final newline removed, 562 words), the entry-level layout keys `shortDescription`, `briefSources`, `timeline`, `uncertain` and `quotationOriginals`, `legacy`, and the new `modernWorks` (7 works). `why` (two changes), `relationsSummary` and `teaser` as `Card_Edits.md` worded them. `secondReading` on the quotations: "same" on [0], [1], [3], [4], "minor" on [5]; [2] stays "checked at card". No other field moved. No person or council is new, so no link was added.
- **Final check:** its one finding (`legacy`, the last paragraph, Jerome and Malchion's record) was already in `antiochene-church-third-century.card.json`; no edit needed. The brief needed no change.
- **Rebuild:** `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed: `cft-website/index.html` and `cft-website/tree/antiochene-church-third-century.html`. The tree page loses its old audio brief, since that recording read the replaced text. `corpus-coverage.json` did not change. The rebuild also rewrote 25 other tree pages, adding audio players for narration files that arrived with main; unrelated, so put back as main has them.
- **Open-Gaps:** entry 466.
- **Ledger:** the story was not listed in `Earlier-Approved.yaml`, so nothing to remove; `python tools/list_story_status.py --write` run.

## Judgment calls

- **`tools/quote_renderings.json`: no listings.** I added four (the Greek-original spans), then took them out. `validate-census.mjs` reads that file only against an entry's `card` or `council` sources, so for a card-less tradition it gave 8 errors ("original.file ... is not among the files ... cites", "no longer stands in"). The eleven other traditions with `quotationOriginals` have no listing either. The four spans are recorded in the entry's `quotationOriginals` with their `secondReading`. Noted in Open-Gaps 466.
- `modernWorks`: `Card_Edits.md` gives the seven works as prose with file short names, not as fields. I made each into title, author, year, publisher and note, wrote the file names out as the work (for example "the English of EE" became "the English of Eusebius's Church History"), and copied the Schwartz item from the `origen` entry as the card edits say. Newman and Watson are named as in the card edits; the titles of volumes 4 and 9 follow the `origen` entry and the Library file names.
- The optional card note (Hilary's "single and undifferentiated") and the optional brief note ("scolded and insulted") were not taken.

## Mark's rulings for this story

- "yes, keep all three as slated": this story only.
- "follow your recomondations": neither tradition is the Open-Gaps 456 shape; this story only.
- "ok release them": this story only.
- "put them in the same merge with anything else that is waiting": this story only (all three stories in one pull request).

## The reviews' counts

Outline check: FIX, 5 blocking, all applied word for word (`Fixes.md`). Brief review: READY WITH FIXES, 2 blocking; 1 was a planted test detail and set aside, 1 applied word for word (`Revision.md`). Final check: FIX, 1 blocking (the card's `legacy`, bar 27), applied; 0 blocking on the brief; quotes SAME 5, MINOR 1, MEANING 0; changed sentence HELD, 3 of 3.

## Cost

Not available to the thread: I cannot read the session record's `total_cost_usd` or any hand's tokens, so no figure is given for the story or for any hand. The batch README records only the batch total of $42.05 when Mark stopped the session, for all three stories; no dollars are estimated here.

## Checks

- `validate-census.mjs`: 628 movements, 736 edges, 10 eras, 0 errors, 4 warnings (shortName length, other entries).
- `validate_census_*.test.mjs`: did not finish in the 10 minutes allowed (killed at the limit, no test result printed); left to CI.
- `atlas-check` and `--edges-only`: edges_differ false, no changes.
- `build_tree_site.mjs`: 0 mismatched.
- `worker.test.mjs`, `generate_tree_pages.test.mjs`: 89 pass, 0 fail.
- `check_live_commentary.py --enforce`: rc 0. `check_open_gaps_numbers.py`: rc 0. `check_spelling.py --enforce`: 0 found. `check_standard_lock.py`: no locked standard file changed.
- `profile_readability`: 562 words, grade 8.7 (names out 8.1), ease 74.0, 20.8 words a sentence, pass.

## Not done

- The `validate_census_*` test run did not finish within 10 minutes on this machine; left to CI.
- No grade or blind comparison of the brief. No new audio recording. `dates`, `voices`, `sourcing`, `documentedStories` and the map years are unchanged (Open-Gaps 466). No Decision-Log entry written. Not committed. Promotion to `live` is Mark's.
