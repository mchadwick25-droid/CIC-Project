# Release: Methodius of Olympus

Mark: "yes, keep all three as slated" (slate, 2026-11-28); "follow your recomondations" (hearts page, 2026-11-28); "ok release them" (2026-11-29).

## What changed

- **Census** (`movements` entry `methodius-of-olympus`): `longDescription` (the brief, final newline removed, 505 words by the scorer), `card` (the new card, with `secondReading` "same" on all three quotations, from `Final_Check.md`), `dates` ("died c. 312"), `teaser` and the new `modernWorks` list, the last two as `Card_Edits.md` worded them. No other field moved. The entry is already linked to `anatolian-church-third-century`, so no link was added.
- **Final check:** the one card change (the counted year 392 given as "about 392", in five places) was already in `methodius-of-olympus.card.json`; no further edit was needed. The brief needed no change.
- **`tools/quote_renderings.json`:** three listings, one per quoted span (A 34179-34180, English printed; EP 35490-35495 and 39240-39241, Greek), `second_reading` pointing at `Final_Check.md`, verdict same. No old listing existed.
- **Rebuild:** `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed: `cft-website/index.html`, `cft-website/tree/methodius-of-olympus.html` and `cft-website/tree/anatolian-church-third-century.html` (its list shows his new dates). `corpus-coverage.json` did not change. The rebuild also rewrote 25 other tree pages, adding audio players for narration files that arrived with main; unrelated, so put back as main has them. The Methodius page loses its old audio brief, since that recording read the replaced text.
- **Open-Gaps:** entries 464 and 465.
- **Ledger:** Methodius was not listed in `Earlier-Approved.yaml` (it holds only its header), so nothing to remove; `python tools/list_story_status.py --write` run.

## Judgment calls

- The census `why` was not replaced, though `Card_Edits.md` worded a new one and the final check found it holds. Mark's rulings say the census correction is logged at release and not made, so it went to Open-Gaps 464.
- The optional notes (the "about" before "half a century"; Thecla and Thekla) were not taken.
- Mark's note says both `why` and `relationsSummary` carry the Plato and "first serious critic" claims. In the file, the Methodius `why` carries Plato only; "first serious critic" is in the Anatolian tradition entry. Entry 464 says so.

## Mark's rulings for this story

- "yes, keep all three as slated": this story only.
- "follow your recomondations": Ordinary tier, at target; this story only.
- "ok release them": this story only.
- "Hold the F and D ones" (Decision-Log, "Release 13 and Peter of Alexandria in one merge", 2026-11-28): this story only; the earlier live text is replaced only now, after this rebuild passed.

## The reviews' counts

Outline check: FIX, 3 blocking, all applied. Brief review: READY WITH FIXES, 3 blocking, all applied word for word. Final check: FIX, 0 blocking on the brief, 1 card finding (bar 27), applied; all three quotes SAME, 4 changed sentences HELD.

Grade, on the old 494-word text: rigor A, craft D, overall D. The 503-word text was not regraded.

## Cost

Not available to the thread: I cannot read the session record's `total_cost_usd` or any hand's tokens, so no figure is given for the story or for any hand (research, outline check, writer, brief review, reviser, card, final check, grade hands). The batch README records only the batch total of $42.05 when Mark stopped the session, for all three stories; no dollars are estimated here.

## Checks

See the report; all pass except as listed below.

- `validate-census.mjs`: 628 movements, 736 edges, 10 eras, 0 errors, 4 warnings (shortName length, other entries).
- `validate_census_*.test.mjs`: see "Not done".
- `atlas-check` and `--edges-only`: edges_differ false, no changes.
- `build_tree_site.mjs`: 0 mismatched.
- `worker.test.mjs`, `generate_tree_pages.test.mjs`: 89 pass, 0 fail.
- `check_live_commentary.py --enforce`: rc 0. `check_open_gaps_numbers.py`: rc 0. `check_spelling.py --enforce`: 0 found. `check_standard_lock.py`: no locked standard file changed.
- `profile_readability`: 505 words, grade 10.2 (names out 8.9), ease 70.5, 22.0 words a sentence, pass.

## Not done

- The `validate_census_*` test run did not finish on this machine within the time given (it ran past ten minutes); left to CI.
- No regrade or new blind comparison of the revised text. No new audio recording. The `why`, `relationsSummary`, `sourcing` and the map years are unchanged (Open-Gaps 464, 465). No Decision-Log entry written. Not committed. Promotion to `live` is Mark's.
