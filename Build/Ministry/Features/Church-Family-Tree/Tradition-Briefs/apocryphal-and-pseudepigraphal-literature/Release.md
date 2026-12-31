# Release: Apocryphal and Pseudepigraphal Literature in Christian Transmission

Released 2026-12-10 in one batch of four, "Writers and literature" (era 1 batch 2), with the Second-Century Greek Apologists, the Latin Apologists and Tertullian's Voice, under `Engine/steps/release.md`, on Mark's word.

## What changed

- **Census entry `apocryphal-and-pseudepigraphal-literature`:** `longDescription` is the brief, 3 parts joined, in place of the earlier one-part text; `briefParts` "Let it be read" 9, "For love of Paul" 7 and "On the day of preparation" 7 paragraphs. The card (`apocryphal-and-pseudepigraphal-literature.card.json`, with items 1 to 10 of `Final_Check.md`) became the entry's `card`.
- **Entry-field changes the card check passed** (`Census_Entry_Edits.md` and `Card_Edits.md`, Entry fields): `dates` "late 2nd to mid 5th c." (item 11); `start` 100 to 180 and `end` 367 to 447 (item 12, Mark's ruling); `teaser`, `sourcing`, `relationsSummary`, `voices[1]` to `voices[4]`, and `legacy` sentence 4 (Pseudo-Matthew, "a Latin book set under the names of Matthew and Jerome"); `documentedStories[0]`, Serapion at Rhossus (the text, with the leave in the brief's own rendering, item 8, and "he says he found" for "measured", item 9; the modern work's note); `documentedStories[1]`, the presbyter and Thecla (`when` "about 200", the text, the modern work's note).
- **`tools/quote_renderings.json`:** unchanged, as for every tradition entry.
- **Rebuilds** (step 4): this brief's notes page with `checks/build_notes.py`; `atlas-sync`; `generate_tree_pages.mjs`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged.
- No recording was run.
- **Open for Mark, recorded in Open-Questions.md:** none; each question there is answered.

## Checks (step 5), each with its output line

Run once for the batch, after all four were in the census.

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings".
- `node --test tools/tests/validate_census_*.test.mjs`: "# fail 0".
- `python -m engine.m6.cli atlas-check`: "pass", "changes": [].
- `python -m engine.m6.cli atlas-check --edges-only`: "edges_differ": false.
- `node tools/build_tree_site.mjs`: "0 mismatched".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# pass 63, # fail 0" for `generate_tree_pages.test.mjs`, after two fixes (the test fixture's `partsEntry` now skips entries with `briefParts`, and the Tertullian `card.briefReferences` restored); the first run failed tests 38 and 57. The worker test file passed in the same run.
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees" on the earlier run. The local re-run timed out, so CI is the gate.
- `python tools/check_standard_lock.py`: left to CI.
- CI on pull request #1971 is the gate for the rest.

## Mark's rulings for this brief

- Release of the batch: "Approved", and again in the release session, "Approved, release all four" (Decision-Log, "Era 1 batch 2 (Writers and literature): release", 2026-12-09).
- Bar 26 and bar 27, the judges outweigh the books: "A: Mend to the plan's weights (Recommended)" (Decision-Log, "Apocryphal and pseudepigraphal literature: the judges outweigh the books", 2026-12-09). Now in the brief; `Evidence.md`; `Open-Questions.md` 1.
- Which of the plan's two numbers governs: "A: The scenes govern (Recommended)" (Decision-Log, "Apocryphal and pseudepigraphal literature: which of the plan's two numbers governs", 2026-12-09). The reader scenes stand, at about 40%; `Evidence.md`, F14; `Open-Questions.md` 2.
- The outside check's standing points: "1: Serapion's judgment (Recommended), 2: Akhmim and Rhossus (Recommended), 3: Peter and Paul order (Recommended)" (Decision-Log, "Tertullian's voice and apocryphal literature: the outside checks' standing points", 2026-12-09). Now in the brief, Parts 1 and 3; `Evidence.md`.
- The map years: "180 to 447 (Recommended)" (Decision-Log, "Apocryphal literature card: the map years", 2026-12-09). Now the entry's `start`, `end` and `dates`.
- The batch hearing's repeats (`Batch-Seat.md`, "Era 1 batch 2"): fix the line repeats only. Now in the brief; `Evidence.md`, "Changed after the batch hearing". The ruling has no Decision-Log entry of its own.
