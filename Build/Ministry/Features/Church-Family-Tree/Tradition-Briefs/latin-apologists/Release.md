# Release: The Latin Apologists

Released 2026-12-10 in one batch of four, "Writers and literature" (era 1 batch 2), with the Second-Century Greek Apologists, Tertullian's Voice, and Apocryphal and Pseudepigraphal Literature, under `Engine/steps/release.md`, on Mark's word.

## What changed

- **Census entry `latin-apologists`:** `longDescription` is the brief, 3 parts joined; `briefParts` "Before the judges" 8, "Christians to the lion" 10 and "The breakwater at Ostia" 8 paragraphs. The card (`latin-apologists.card.json`, with the card check's changes in `Card_Edits.md` E10) became the entry's `card`.
- **Entry-field changes the card check passed** (`Census_Entry_Edits.md` and `Card_Edits.md` E9): `start` 197 to 200 and `end` 320 to 317 (Mark's ruling); the `people` years, Arnobius 295 to 300 (Mark's ruling), Minucius Felix 200 and Commodianus 303, with the people reordered; `voices` (Tertullian, Minucius Felix, Arnobius "by the account of Jerome's Chronicle", Commodianus, Lactantius); `why`, `teaser`, `sourcing` and `relationsSummary` as E9 words them; `legacy`, with the Renaissance sentence dropped and the Gelasian list's sentence ending "which ends by declaring such books condemned with their authors; who made it, and when, is disputed" (Mark's ruling).
- **The documented story "The Morning the Church at Nicomedia Came Down":** rewritten whole (`Census_Entry_Edits.md`, "documentedStories ... (rewritten)") and checked (`Story_Check.md`). The book On the Deaths of the Persecutors is no longer told as Lactantius's, and the claims E7 found unheld are gone. The check's one FIX is applied: the man's scorn is reported without quotation marks, as no research row carries the line.
- **Not applied:** Cyprian in the `people` list. His entry, `cyprian-of-carthage`, is told within `latin-pastoral-congregational-christianity`, and the validator rejects it here. The checker recommends a census link instead, `latin-apologists` to `cyprian-of-carthage`, "in contact with"; it is not made.
- **The map page's `RIVER_ORIGINS` record** (`cft-website/index.html`): lane 5 now has basis lineage, link `post-apostolic-house-church--roman-church-third-century`. This follows from the new start year, 200, under the validator's rule for river origins.
- **`tools/quote_renderings.json`:** unchanged, as for every tradition entry.
- **Rebuilds** (step 4): this brief's notes page with `checks/build_notes.py`; `atlas-sync`; `generate_tree_pages.mjs`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged.
- No recording was run.
- **Open for Mark, recorded in Open-Questions.md:** 1, Cyprian in the people list (A, a census link, recommended; B, leave Cyprian out of the card's people).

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
- The outside check's standing point: "The checker's words (Recommended)" (Decision-Log, "Latin apologists: the outside check's standing point", 2026-12-09). Now in the brief, Part 2, paragraph 4; `Evidence.md`, "Changed after the outside check".
- The map years: "200, 317, Arnobius 300 (Recommended)" (Decision-Log, "Latin apologists card: the map years", 2026-12-09). Now the entry's `start`, `end` and Arnobius's `people` year; `Open-Questions.md` 3.
- The Gelasian list: "Say it condemns (Recommended)" (Decision-Log, "Latin apologists card: the Gelasian list", 2026-12-09). Now in the card's Gelasian list note and the entry's `legacy`; `Open-Questions.md` 2.
- The Nicomedia story: rewrite it first, before release. Now in the census story, `Census_Entry_Edits.md` and `Story_Check.md`. The ruling has no Decision-Log entry of its own.
- The batch hearing's repeats (`Batch-Seat.md`, "Era 1 batch 2"): fix the line repeats only. No line of this brief changed under it; the mends are in the later briefs (`tertullian-s-voice/Evidence.md`, `apocryphal-and-pseudepigraphal-literature/Evidence.md`, "Changed after the batch hearing"). The ruling has no Decision-Log entry of its own.
