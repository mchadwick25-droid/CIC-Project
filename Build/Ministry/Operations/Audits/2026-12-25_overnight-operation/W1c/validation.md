# Validation of the W1c candidates, second pass

**Gates.** `validate.py <world>` loads a world's records, runs every gate in `engine.m1.gates.run_all`, then lays the candidates over that copy in memory and runs the gates again. It reports only the differences. No record on disk is changed and no model is called.

    env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY python3 Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1c/validate.py ijc

**Result, 2026-12-25.** No new gate finding in any of the five worlds. The higher overlay totals are the `status-ready` gate naming each draft, which the brief requires.

| World | Candidates | Findings before | Findings after | Expected, for draft status | New |
|---|---|---|---|---|---|
| ijc | 21 | 51 | 65 | 18 | 0 |
| hal | 26 | 45 | 60 | 19 | 0 |
| pahc | 27 | 44 | 66 | 22 | 0 |
| rzg | 25 | 31 | 47 | 23 | 0 |
| witt | 20 | 106 | 121 | 15 | 0 |

"After" can be lower than "before" plus the expected drafts, because some candidates clear an old reading-level finding. Full output: `validation_<world>.json`.

**Minimal edits.** `render_minimal.py` changes only the words that differ and keeps the original layout, quoting and line breaks. It reads each result back and stops if any field differs from what was intended.

**Safeguards.** `guard_check.py` lists every guard that a candidate no longer carries word for word, and every guard it adds. Each was read by hand.

**To rebuild**, from the repository root, in this order: `correction_pass.py` (first pass from commit 1714166c, plus `corrections.py`), `draw_sample.py`, `sample_results.py`, `update_findings.py` with the two reviewers' verdict files, `fault_rate.py`. The scripts in `first-pass/` are kept for the record and are no longer used.

**What the gates do not show.** They test shape, reading level, quotation wording and record links. They do not test whether a claim is true. No reviewer has read these corrected candidates.
