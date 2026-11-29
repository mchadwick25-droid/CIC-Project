# Release: The Anatolian Church in the Third Century

Mark: "yes, keep all three as slated" (slate, 2026-11-28); "follow your recomondations" (hearts page, 2026-11-28); "ok release them" (2026-11-29); "put them in the same merge with anything else that is waiting" (2026-11-29).

## What changed

- **Census** (`movements` entry `anatolian-church-third-century`, a tradition with no `card`): `longDescription` (the brief, final newline removed, 666 words); the card file's keys `shortDescription`, `briefSources`, `timeline`, `legacy` and `uncertain` in place, and the new `quotationOriginals` (4), `briefReferences` (16), `sources` (14) and `modernWorks` (14); `why`, `relationsSummary` and `teaser` as `Card_Edits.md` worded them. `secondReading` "same" on quotations [0], [1] and [3]; [2] ("those turning back") stays "checked at card". The Van Dam item moved from `documentedStories[0].sources` to its `modernWorks`, word for word. No other field moved. No person or council is new, so no link was added.
- **Final check:** C1 (`quotationOriginals[0].printed`, " Wherefore it seemed good to" out) was already in the card file. C2 (Firmilian line, "From this a severe persecution...") is optional and was not taken. The brief needed no change.
- **Rebuild:** `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed for this story: `cft-website/index.html` and `cft-website/tree/anatolian-church-third-century.html` (the tree page loses its old audio brief, which read the replaced text). `corpus-coverage.json` did not change. The rebuild also rewrote 25 other tree pages, adding audio players for narration that arrived with main; unrelated, put back. The Methodius and Antiochene pages came out as they already were.
- **Open-Gaps:** entry 467.
- **Ledger:** the story was not listed in `Earlier-Approved.yaml`, so nothing to remove; `python tools/list_story_status.py --write` run.

## Judgment calls

- **Part of 464 now closes.** 464 recorded that this entry's `why` and `relationsSummary` carry "Origen's first serious critic". Both are replaced as the card edits worded them, so that part is closed; the Methodius part stays open. 467 says so (464 itself is append-only and not edited).
- **`tools/quote_renderings.json`: no listings.** As the Antiochene hand found, `validate-census.mjs` reads that file only for entries with a `card` or `council`; this tradition has neither. The four spans are recorded in `quotationOriginals` with their `secondReading`. Noted in 467.
- **Left for Mark** (in 467): the card `legacy` line "and it is still there" (no source); the other not-found lines; `voices[1]` and `voices[2]` and the "After the Raid" story, flagged in `Card_Edits.md` section 4 with no edit proposed.

## Mark's rulings for this story

- "yes, keep all three as slated": this story only.
- "follow your recomondations": the tradition is judged not the Open-Gaps 456 shape; this story only.
- "ok release them": this story only.
- "put them in the same merge with anything else that is waiting": this story only (all three stories in one pull request).

## The reviews' counts

Outline check: counts in `Outline_Check.md` and `Fixes.md`, applied. Brief review: upheld findings applied word for word (`Review.md`, `Revision.md`: 2 blocking, 3 notes, 1 taken). Final check: FIX, 0 blocking on the brief, 2 card changes (C1 applied, C2 optional, not taken); quotes SAME 3, MINOR 0, MEANING 0, 1 checked at card and held; changed sentences HELD, 6 of 6.

## Cost

Not available to the thread: I cannot read the session record's `total_cost_usd` or any hand's tokens, so no figure is given for the story or any hand. The batch README records only $42.05 for the whole batch when Mark stopped the session. No dollars are estimated.

## Checks

- `validate-census.mjs`: 628 movements, 736 edges, 10 eras, 0 errors, 4 warnings (shortName length).
- `validate_census_*.test.mjs`: not finished in the 10 minutes allowed; left to CI.
- `atlas-check` and `--edges-only`: edges_differ false, no changes.
- `build_tree_site.mjs`: 0 mismatched.
- `worker.test.mjs`, `generate_tree_pages.test.mjs`: 89 pass, 0 fail.
- `check_live_commentary.py --enforce`: rc 0. `check_open_gaps_numbers.py`: rc 0. `check_spelling.py --enforce`: 0 found. `check_standard_lock.py`: no locked standard file changed.
- `profile_readability`: 666 words, grade 9.3 (names out 8.3), ease 73.8, 21.5 words a sentence, pass.

## Not done

- The `validate_census_*` run is left to CI. No grade or blind comparison of the brief. No new audio recording. `dates`, `voices`, `sourcing`, `documentedStories` (apart from the Van Dam move) and map years are unchanged (467). No Decision-Log entry written. Not committed. Promotion to `live` is Mark's.
