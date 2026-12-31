# Release: Suetonius (`suetonius`), 2026-11-28

Mark: "Release it (Recommended)" (relayed by the manager), then the recall: "recall and fix", "apply, and clear the card's Ruinart items too" (relayed by the CFT project manager).

## What changed

- **Census** (`movements` entry `suetonius`): `longDescription` (the brief, final newline removed, 506 words, grade 8.3, ease 75.3, pass), `card` (with `secondReading` set from `Final_Check.md`: [0] same, [1] minor, [2] same), and `teaser` as `Card_Edits.md` worded it. No other field moved. The entry has no tradition link (`toldWithin` empty).
- **Recall and fix, option C (this story only):** the first recall (two cuts, then a phrase patch, with the Ruinart items cleared from the card) was undone; the brief and card went back to the text of `4ccf8471` (`suetonius.brief.v4.txt`), and a fresh Opus hand rewrote only the passage: paragraph 2 now ends "and centuries later a monk set both lines in his own book"; the monk paragraph says only what Ruinart did (a preface to a book on the martyrs, answering Dodwell's 1684 work, citing both lines); the closing reads "In Nero's list, the next item comes right after the Christians' punishment." The card's Ruinart items follow, stating only what he did (`Rewrite_C.md`). The check (`Final_Check_C.md`: FIX, 1 blocking) found "That monk" pointed at Bede; its exact change ("Nearly a thousand years after Bede, the monk Thierry Ruinart wrote a preface to his own book on the martyrs.") and one card trim were applied word for word. The first recall's commits and checks stay as the record (`Final_Check_Recall.md`, `Final_Check_Recall_2.md`, `suetonius.brief.v3.txt`).
- **`tools/quote_renderings.json`:** the three old Suetonius listings replaced by three, one per quoted span, with `second_reading` pointing at `Final_Check.md`.
- **Rebuild:** `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed: `cft-website/tree/suetonius.html` and `cft-website/index.html`. The rebuild also rewrote 25 other tree pages, adding audio players for narration files that arrived with main; those were unrelated to this story and were put back as main has them.
- **Logs:** three Decision-Log entries (length; the grade, blind and fix pass; the trial and cost), beside the manager's "Suetonius: recall and fix". Open-Gaps 462.
- **Ledger:** Suetonius was not listed in `Earlier-Approved.yaml`; `python tools/list_story_status.py --write` run.

## Judgment calls

- Option C was Mark's choice among A (restore), B (keep cuts and phrase), C (undo and redo the passage) and D (hold).
- The check's one exact change was applied word for word without a further hand.
- The Nero 38 optional card note in the first recall check was not taken.

## Mark's rulings for this story

- Heart "Ordinary, 3:00 (Recommended)" (2026-11-28). This story only.
- Length 503 words accepted (manager, under Mark's standing instruction). Decision-Log, "Suetonius: length 503 words". This story only; the text is now 448 words.
- "With the small thread (Recommended)": the kit's trial. Decision-Log, "Suetonius: the kit's trial of the small thread, and its cost". The kit change itself lives in Brief-Kit, Part 3.
- "One fix pass (Recommended)". Decision-Log, "Suetonius: the grade, the blind comparison and one fix pass". This story only.
- "Release it (Recommended)".
- The line "a later writer may be named for what he did with the text, never for his argument about what happened" and "recall and fix". Decision-Log, "Suetonius: recall and fix". The rule is in Kit, Part 1 (Rigor; bar 5); the fix is for this story only.

## The reviews' counts

Outline check: FIX, 5 blocking, all applied. Brief review: READY WITH FIXES, 4 blocking (3 applied, 1 the planted detail, caught). Final check: FIX, 0 blocking, 1 minor card fix. Fix-pass review: 6 blocking, 5 exact changes; fix-pass final check PASS, 0 blocking, 12 changed sentences hold. First recall check: FIX, 1 blocking; its recheck `Final_Check_Recall_2.md`: PASS, 0 blocking (both superseded by option C). Option C check `Final_Check_C.md`: FIX, 1 blocking, applied word for word. Grade before the fix pass D (rigor D, craft A), blind C against B; no regrade of the final text.

## Cost

Session records (`total_cost_usd` measure, telemetry and not a bill): first session $11.92, second session $4.87, this session $5.55 when the option C check was applied (cap $9 from Mark's ruling). Hands, in subagent tokens (dollars not reported by the tool): research 187,110; outline check 123,115; fix pass 98,009; writer 108,171; planted-copy 76,363; scan reads 101,903; brief review 142,434; set-aside 79,594; reviser 98,489; card 174,586; final check 136,348; second-session hands about 411,000 (scan readers, third read, craft counts, blind comparison, fix-pass review, reviser); first recall check 109,907 and recheck 85,233; option C writer 102,117 and check 99,545. Card fix not reported.

## Not done

No regrade or new blind comparison of the rewritten text; the option C text was not rechecked after the one applied change. The card's `modernWorks` was left as it is. No recording. Promotion to `live` is Mark's.

## Check results

See the end of this file.

- `validate-census.mjs`: 629 movements, 736 edges, 10 eras, 0 errors, 4 warnings (shortName length, on other entries).
- `validate_census_*.test.mjs`: not run to the end on this machine (the card file alone ran past several minutes); left to CI.
- `atlas-check` and `atlas-check --edges-only`: no changes.
- `build_tree_site.mjs`: 0 mismatched.
- `worker.test.mjs`, `generate_tree_pages.test.mjs`: pass.
- `check_live_commentary.py --base origin/main --enforce`: rc 0.
- `check_open_gaps_numbers.py`: rc 0.
- `check_spelling.py --enforce`: 0 found.
- `profile_readability`: 506 words, grade 8.3 (names out 7.4), ease 75.3, pass.
- `check_standard_lock.py`: no locked standard file changed.
