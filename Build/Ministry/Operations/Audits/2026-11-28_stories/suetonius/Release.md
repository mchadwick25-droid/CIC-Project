# Release: Suetonius (`suetonius`), 2026-11-28

Mark: "Release it (Recommended)" (relayed by the manager), then the recall: "recall and fix", "apply, and clear the card's Ruinart items too" (relayed by the CFT project manager).

## What changed

- **Census** (`movements` entry `suetonius`): `longDescription` (the brief, final newline removed, 448 words, grade 8.3, ease 75.5, pass), `card` (with `secondReading` set from `Final_Check.md`: [0] same, [1] minor, [2] same), and `teaser` as `Card_Edits.md` worded it. No other field moved. The entry has no tradition link (`toldWithin` empty).
- **Recall and fix (this story only):** the clause "and a later scholar built an argument on where one of his lines stood" and the monk's paragraph cut from the brief (`suetonius.brief.v3.txt` is the text before); "The next item in Suetonius's list follows at once:" became "..., after the Christians' punishment, follows at once:" (the recall check's exact change); on the card, the Ruinart `briefReferences` entry, the `briefSources` entry, the `timeline` group, the third `legacy.remembered` item and the `sources.about` entry removed. Listed in `Card_Edits.md`.
- **`tools/quote_renderings.json`:** the three old Suetonius listings replaced by three, one per quoted span, with `second_reading` pointing at `Final_Check.md`.
- **Rebuild:** `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed: `cft-website/tree/suetonius.html` and `cft-website/index.html`. The rebuild also rewrote 25 other tree pages, adding audio players for narration files that arrived with main; those were unrelated to this story and were put back as main has them.
- **Logs:** three Decision-Log entries (length; the grade, blind and fix pass; the trial and cost), beside the manager's "Suetonius: recall and fix". Open-Gaps 462.
- **Ledger:** Suetonius was not listed in `Earlier-Approved.yaml`; `python tools/list_story_status.py --write` run.

## Judgment calls

- The recall's two cuts and card removals were applied as the manager relayed them; the stray comma my first cut left ("by,.") was fixed to the ruled text.
- The recall check's one blocking finding (the "next item" sentence) went to the manager, who relayed Mark's "apply"; the change is word for word from `Final_Check_Recall.md`.
- The Nero 38 optional card note in the recall check was not taken.

## Mark's rulings for this story

- Heart "Ordinary, 3:00 (Recommended)" (2026-11-28). This story only.
- Length 503 words accepted (manager, under Mark's standing instruction). Decision-Log, "Suetonius: length 503 words". This story only; the text is now 448 words.
- "With the small thread (Recommended)": the kit's trial. Decision-Log, "Suetonius: the kit's trial of the small thread, and its cost". The kit change itself lives in Brief-Kit, Part 3.
- "One fix pass (Recommended)". Decision-Log, "Suetonius: the grade, the blind comparison and one fix pass". This story only.
- "Release it (Recommended)".
- The line "a later writer may be named for what he did with the text, never for his argument about what happened" and "recall and fix". Decision-Log, "Suetonius: recall and fix". The rule is in Kit, Part 1 (Rigor; bar 5); the fix is for this story only.

## The reviews' counts

Outline check: FIX, 5 blocking, all applied. Brief review: READY WITH FIXES, 4 blocking (3 applied, 1 the planted detail, caught). Final check: FIX, 0 blocking, 1 minor card fix. Fix-pass review: 6 blocking, 5 exact changes; fix-pass final check PASS, 0 blocking, 12 changed sentences hold. Recall check: FIX, 1 blocking (settled by one exact change); recheck `Final_Check_Recall_2.md`: PASS, 0 blocking. Grade before the fix pass D (rigor D, craft A), blind C against B; no regrade of the final text.

## Cost

Session records (`total_cost_usd` measure, telemetry and not a bill): first session $11.92, second session $4.87, this session $2.76 when the recall recheck passed. Hands, in subagent tokens (dollars not reported by the tool): research 187,110; outline check 123,115; fix pass 98,009; writer 108,171; planted-copy 76,363; scan reads 101,903; brief review 142,434; set-aside 79,594; reviser 98,489; card 174,586; final check 136,348; second-session hands about 411,000 (scan readers, third read, craft counts, blind comparison, fix-pass review, reviser); recall check 109,907; recheck 85,233. Card fix not reported.

## Not done

No regrade or new blind comparison of the recalled text. The card's `modernWorks` was left as it is. No recording. Promotion to `live` is Mark's.

## Check results

See the end of this file.
