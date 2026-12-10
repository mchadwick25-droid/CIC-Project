# Release: The Second-Century Greek Apologists

Released 2026-12-10 in one batch of four, "Writers and literature" (era 1 batch 2), with the Latin Apologists, Tertullian's Voice, and Apocryphal and Pseudepigraphal Literature, under `Engine/steps/release.md`, on Mark's word.

## What changed

- **Census entry `greek-apologists-second-century`:** `longDescription` is the brief, 3 parts joined; `briefParts` "A New People" 10, "A Morning in the Colonnade" 8 and "For the Name of Christian" 6 paragraphs. The card (`greek-apologists-second-century.card.json`, with FIX 1 to 14 of `Final_Check.md` and the four `secondReading` verdicts) became the entry's `card`.
- **Entry-field changes the card check passed** (`Census_Entry_Edits.md`): `start` 124 to 125 and Quadratus's `people` year 124 to 125 (Mark's ruling); `sourcing` (FIX 15: the surviving works, the Dialogue and the Epistle with gaps in their manuscripts); `relationsSummary` (FIX 16: Theophilus bishop of Antioch "by Eusebius's word"); `documentedStories[0]`, Justin's trial (FIX 17 to 19: `when` under Marcus Aurelius by Eusebius's word, five text spans, and the caveat); `documentedStories[1]` (FIX 20 and 21: `when` under Antoninus Pius, and two text spans). The other E9 fields of `Card_Edits.md` (`why`, `teaser`, `voices`, `legacy`, and the second `relationsSummary` change) as E9 words them.
- **Not applied:** the Thundering Legion, which by Mark's ruling goes on the batch's waiting list and nowhere on this entry; `end` 200, on which the checker gave no words; `Final_Check.md` Notes 1 to 3, never blocking and not worded as fixes.
- **`tools/quote_renderings.json`:** unchanged, as for every tradition entry.
- **Rebuilds** (step 4): this brief's notes page with `checks/build_notes.py`; `atlas-sync`; `generate_tree_pages.mjs`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged.
- **For the batch:** `Build/tools/generate_tree_pages.test.mjs`, `partsEntry` now skips entries with `briefParts`, because this entry now has parts. No recording was run.
- **Open for Mark, recorded in Open-Questions.md:** 1, whether the Greek printed wording stays off the Justin, Second Apology 13 quote (A, take it off, as applied; B, keep the Greek as the scan prints it).

## Checks (step 5), each with its output line

Run once for the batch, after all four were in the census.

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings".
- `node --test tools/tests/validate_census_*.test.mjs`: "# fail 0".
- `python -m engine.m6.cli atlas-check`: "pass", "changes": [].
- `python -m engine.m6.cli atlas-check --edges-only`: "edges_differ": false.
- `node tools/build_tree_site.mjs`: "0 mismatched".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# pass 63, # fail 0" for `generate_tree_pages.test.mjs`, after the test fixture change above and the restored Tertullian `card.briefReferences`; the first run failed tests 38 and 57. The worker test file passed in the same run.
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees" on the earlier run. The local re-run timed out, so CI is the gate.
- `python tools/check_standard_lock.py`: left to CI.
- CI on pull request #1971 is the gate for the rest.

## Mark's rulings for this brief

- Release of the batch: "Approved", and again in the release session, "Approved, release all four" (Decision-Log, "Era 1 batch 2 (Writers and literature): release", 2026-12-09).
- The map start year: "125 (Recommended)" (Decision-Log, "Greek apologists card: the map start year", 2026-12-09). Now the entry's `start` and Quadratus's `people` year.
- The Thundering Legion: "Waiting list (Recommended)" (Decision-Log, "The Thundering Legion: where the story lives", 2026-12-09). Off this card, on the batch's waiting list.
- The outside check's standing points: "1: Informers, plain word (Recommended)" (Decision-Log, "Greek apologists: the outside check's standing points", 2026-12-09). Now in the brief, Part 1, paragraph 6; `Evidence.md`, the outside check row. Points 2 and 3 stand as written.
- The batch hearing's repeats (`Batch-Seat.md`, "Era 1 batch 2"): fix the line repeats only. This brief was heard first, so its lines stand; the mends are in the later briefs. The ruling has no Decision-Log entry of its own; it is recorded in `tertullian-s-voice/Evidence.md` and `apocryphal-and-pseudepigraphal-literature/Evidence.md`, "Changed after the batch hearing".
