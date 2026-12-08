# Release: Ignatius of Antioch

Released 2026-12-08 under `Engine/steps/release.md`, on Mark's word, with its recording made for production in the same pull request.

## What changed

- **Census entry `ignatius-of-antioch`:** `longDescription` is the brief, 2 parts joined (7,300 characters); `briefParts` 10 and 11 paragraphs ("From Syria to Rome", "The cry at Philadelphia"). The card is `card`, with the card check's fixes and its `secondReading` (3 minor, 3 same). No other field of the entry changed; `start`, `end` and `activeYear` stay 107.
- **`tools/quote_renderings.json`:** the three earlier Ignatius listings removed (two no longer stood in the brief) and eight added, one for each quoted span in our own English (record: `Final_Check.md`).
- **Rebuilds** (step 4): the notes page `cft-website/tree/notes/ignatius-of-antioch.html` with `checks/build_notes.py`; `atlas-sync`; `generate_tree_pages.mjs`, which changed this brief's tree page, its tradition's page and `cft-website/index.html`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged. No other census entry changed.

## Recording

- **Settings, as the run printed them and as `Brief-Kit/Recording_Settings.md` gives them:** voice `Xb7hH8MSUJpSbSDYk0k2` (Alice), model `eleven_multilingual_v2`, output `mp3_44100_128` (requested as `pcm_44100`), settings `{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true,"speed":0.95}`, no audio tags, one request, no joins.
- **Text changes the run printed:** respellings, Eusebius to "Yoosebius" once; spoken numbers, 1 date and 2 years.
- **Spend:** 1 item, 1 request, 7,300 characters of text, 7,338 sent, 3,558 credits charged, under a cap of 24,000. Request id `9I7YeEwN2aiPmHjjRjPO`.
- **Minute check:** attempt 1 of 3 passed. Nine minutes at −21.1 to −21.6 LUFS and 201.2 to 210.6 Hz, against Alice's −22.1 LUFS and 208 Hz.
- **Loudness:** measured −21.8 LUFS, gain −1.70 dB, result −23.5 LUFS, true peak −3.1 dBTP. Measured again on the published file with `check_narration_chunk.py --per-minute`: −23.5 LUFS, median 205.8 Hz, pass.
- **Read-back** (faster-whisper `small.en`, run locally): 2 differences from the approved text. "23rd" for "twenty-third" is the recogniser's digits. At 1:02, after "years at Antioch", the recogniser hears a short extra sound (0.16 seconds, "at"); `base.en` and `medium.en` hear the word as "Antiochuk" and "Antiochut", so it is a tail on the name, not a wrong word. Names heard in the recogniser's own spelling, not counted: Damas, Tralles, Agathopus, Theodoret, Cyrrhus.
- **Paragraph times:** `align_tree_narration.py --only ignatius-of-antioch` placed every paragraph.

## Checks (step 5), each with its output line

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings" (the four warnings are short names of other entries).
- `node --test tools/tests/validate_census_*.test.mjs`: "# pass 146, # fail 0".
- `python -m engine.m6.cli atlas-check`: "stories_differ": false, "changes": [].
- `python -m engine.m6.cli atlas-check --edges-only`: "changes": [].
- `node tools/build_tree_site.mjs`: "tree site: 1789 own files (the map page slimmed, 628 tradition card files and 6 river card files added), 175 shared files, 0 mismatched, in .build/tree/".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# fail 0".
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees".
- `python tools/check_standard_lock.py --base origin/main`: "No locked standard file changed."

## Mark's rulings for this brief

- The brief: Mark, "approve the brief" (Decision-Log, "Ignatius of Antioch: brief approved, year kept, released with its recording", 2026-12-08).
- The tree year stays 107: Mark, "Keep 107 (Recommended)" (same entry); now in the entry's `start`, `end`, `activeYear` and `dates`.
- Release and recording with no sample: Mark, "no sample, just release and audio and publish" (same entry); now in this release and `Brief-Kit/Recording_Settings.md`.
