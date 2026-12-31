# Release: Tertullian's Voice

Released 2026-12-10 in one batch of four, "Writers and literature" (era 1 batch 2), with the Second-Century Greek Apologists, the Latin Apologists, and Apocryphal and Pseudepigraphal Literature, under `Engine/steps/release.md`, on Mark's word.

## What changed

- **Census entry `tertullian-s-voice`:** `longDescription` is the brief, 3 parts joined; `briefParts` "Martyrs-to-be" 10, "The heir of the apostles" 9 and "The crown in his hand" 9 paragraphs. The card (`tertullian-s-voice.card.json`, with FIX 1 to 11 of `Final_Check.md` and the four `secondReading` verdicts) became the entry's `card`. Its `card.briefReferences`, which the release merge dropped, was restored.
- **Entry-field changes the card check passed** (`Census_Entry_Edits.md`, FIX 12 to 14 and Mark's ruling): `dates` "Around the year 200"; `start` and `activeYear` 197 to 200; `voices[0]`, "a writer in Latin at Carthage, around the year 200"; `documentedStories[0]`, "The Soldier Who Would Not Wear the Crown" (`when` "date unknown", new `teaser`, `text` and `caveat`, the source note, the Barnes entry moved from `sources` to the story's `modernWorks`); `documentedStories[1]` ("date unknown", tier 1, checked against the primary text in translation, new `teaser`, `text` and `caveat`, the Martyrdom of Polycarp and de Ste. Croix entries out of `sources`, de Ste. Croix in the story's `modernWorks`). The entry's seven `modernWorks` are unchanged; the card's copy is removed (FIX 10).
- **Not applied:** `end` 220, which no held source gives, stays as it is and is open; the Told elsewhere list (the card's former `connections`), which has no census field and stays in `Card-Handover.md`; `reviewStatus` and `kind`.
- **`tools/quote_renderings.json`:** six old listings for this entry removed and three added.
- **Brief text** (release, American spelling): "theatre" and "travellers" made "theater" and "travelers" in the part files, the joined brief and the census.
- **Rebuilds** (step 4): this brief's notes page with `checks/build_notes.py`; `atlas-sync`; `generate_tree_pages.mjs`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged.
- No recording was run.
- **Open for Mark, recorded in Open-Questions.md:** 2, the end year 220 (A, keep 220 and list it as not held, recommended for now; B, drop the end year), and where the Told elsewhere list lives (A, the brief's notes page only, recommended; B, a new census field); 3, the entry's kind (A, keep it a tradition for this batch, recommended; B, move it to the person kind and rerun the plan test).

## Checks (step 5), each with its output line

Run once for the batch, after all four were in the census.

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings".
- `node --test tools/tests/validate_census_*.test.mjs`: "# fail 0".
- `python -m engine.m6.cli atlas-check`: "pass", "changes": [].
- `python -m engine.m6.cli atlas-check --edges-only`: "edges_differ": false.
- `node tools/build_tree_site.mjs`: "0 mismatched".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# pass 63, # fail 0" for `generate_tree_pages.test.mjs`, after two fixes (this entry's `card.briefReferences` restored, and the test fixture's `partsEntry` now skips entries with `briefParts`); the first run failed tests 38 and 57. The worker test file passed in the same run.
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees" on the earlier run. The local re-run timed out, so CI is the gate.
- `python tools/check_standard_lock.py`: left to CI.
- CI on pull request #1971 is the gate for the rest.

## Mark's rulings for this brief

- Release of the batch: "Approved", and again in the release session, "Approved, release all four" (Decision-Log, "Era 1 batch 2 (Writers and literature): release", 2026-12-09).
- Bar 26, the writers' story: "A: Mend toward the churches (Recommended)" (Decision-Log, "Tertullian's voice: four seats hear the writers' story", 2026-12-09). Now in the brief, Parts 2 and 3; `Evidence.md`; `Open-Questions.md` 1.
- The outside check's standing points: "1: Greek philosophy (Recommended), 2: Shifts not allowed (Recommended)" (Decision-Log, "Tertullian's voice and apocryphal literature: the outside checks' standing points", 2026-12-09). Now in the brief, Part 2, paragraph 3, and Part 3, paragraph 4; `Evidence.md`.
- The map years: "200 for both (Recommended)" (Decision-Log, "Tertullian's voice card: the map years", 2026-12-09). Now the entry's `start`, `activeYear` and `dates`; the end year 220 stays open.
- The batch hearing's repeats (`Batch-Seat.md`, "Era 1 batch 2"): mend the line repeats only, and leave the tics. Now in the brief; `Evidence.md`, "Changed after the batch hearing". The ruling has no Decision-Log entry of its own.
