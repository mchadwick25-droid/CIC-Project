# W1b validation

All commands run from the repository root. No model, key or paid service was used. `run_gates.py` removes the four keys from its environment first.

| Step | Command | Result |
|---|---|---|
| Screen | `python3 W1b/scripts/screen.py W1b/screening.csv` | 412 claim records: gallic 156, don 153, lpc 103 |
| Build candidates | `python3 W1b/scripts/build_candidates.py` | 163 written (160 candidates, 3 held for Mark), 0 failed edits. Each edit is an exact replacement in the current record and must match once. |
| Gates | `python3 W1b/scripts/run_gates.py lpc` (also `don`, `gallic`) | table below |
| New quotations | `python3 W1b/scripts/check_new_quotes.py` | 60 found in a cited file, 56 reported as not found. I read them. They are stretches of text between two quotations, my own renderings from Latin (listed below), or real quotations that a footnote or an ellipsis breaks up, which I checked by eye in the source. |

`run_gates.py` runs the engine's own battery (`engine.m1.gates.run_all`, every gate registered in `GATES`) twice per world: once on the unchanged records and once with the candidates laid over them in memory. Nothing under `records/` was written.

| World | Candidates | Findings before | Findings after | New findings |
|---|---|---|---|---|
| lpc | 24 | 56 | 79 | 23, all `status-ready` |
| don | 101 | 239 | 305 | 82 `status-ready`, 2 readability; 18 readability findings cleared |
| gallic | 35 | 172 | 201 | 32, all `status-ready`; 3 readability findings cleared |

The `status-ready` findings are expected: a draft may not compile into a package. Records the gate exempts do not raise it.

The two readability lines are `don.core.donatism` (formation logic 51.2; the live record scores 48.7 and already failed) and `don.force.caecilianist-victory-selects-survivors` (48.9; the live record scores 46.0 and already failed).

The full output is in `gate-results.txt`.

The gates do not test whether an interpretation is true. They say nothing about the findings themselves.

## What the candidates change besides wording
- `status: draft` and `use_note.status: provisional` on every one.
- `verification_state` and `formation_confidence` are unchanged from the live records. Someone should decide them when a candidate is accepted.
- The note below the front matter is kept as it stands in the live record. Two notes now conflict with their record, and a line under each says so (`don.dw.the-line-we-actually-drew`, `don.dw.who-decides-a-disputed-case`).
- Added notes name evidence that has no source record yet: Jerome and Gennadius on lost Donatist books, Augustine's Breviculus Collationis, and De gestis cum Emerito.

## My own renderings from Latin
These need a second Latin reader before any candidate is accepted: Adeodatus at Carthage in 411 (W1b-001); Hilary and Eucherius on Lerins (W1b-025 to 028, 033, 034, 155); the letter of Januarianus (W1b-089 to 093, 107, 128, 154); Emeritus in 418 (W1b-089, 094); Victoria (W1b-032, 129); Prosper and Hilary, Letters 225 and 226 (W1b-087, 088, 136, 137); Faustus (W1b-153); Paesius and John (W1b-161).

## Correction pass on the reviewer's verdicts
Read from `claude/overnight-review`, `review/verdicts.jsonl`. All requested changes were made after re-reading the source: W1b-002, 020, 026, 028, 033, 037, 061, 062, 067, 081. W1b-013 and 061 are now graded major, as the reviewer argued. W1b-071, 072 and 123 moved to `held-for-mark/`. The control `don.limit.no-ordinary-day-survives` is now finding W1b-129. I disagreed with none of them.

## Absence claims searched again
`scripts/loose_search.py` ignores spacing, line breaks and hyphens. The absence claims that rested on a search still hold: no Lucilla or Majorinus in the martyr text (W1b-061); no Cassian and nothing of Tours in Letters 225 and 226 (W1b-087, 136); no "in our place" in Cassian On the Incarnation or in Salvian (`gallic.dw.one-person-two-substances`).

## Does each source belong to its world?
Every false-silence finding was compared with the world's source records and `cic/corpus-map/`. All the authors fall within their world's dates or are named by its source records. Four sources need a source record, or a corpus-map entry for that world, before a candidate is accepted: Augustine's Breviculus Collationis (in the donatism map, no source record); Jerome and Gennadius on Donatist writers (don, outside witnesses); Augustine on the Psalms (don, W1b-102); and Letters 225 and 226 in PL 33 (gallic; the world's own source record names them as absent).

## Random second look
`scripts/sample_correct.py` draws the sample. Result: 4 of 45 faulty (W1b-156, 158, 159, 161). The 95% range, by the exact binomial method, is 2% to 21%.

## Final pass on the reviewer's second round
- Changed as asked: W1b-092 (no longer says "only four"), 093, 104, 105, 106, 117, 120. W1b-155 is now graded major. The line reference in W1b-090 and 091 is corrected to 246-250.
- Added, because the reviewer found them among records I had judged correct: W1b-162 to 165.

## Guards and limits
`scripts/check_guards.py` lists every guard in a live record that its draft no longer carries word for word. I read the list for all 163 drafts. Most differences are the corrected claims themselves. The reviewer found no guard missing; I restored three that I judged worth keeping beside the new wording:
- `don.dw.the-line-we-actually-drew`: calling a baptism empty did not mean calling the person damned.
- `don.dw.hypocrites-and-those-who-left`: no claim that the Donatists worked out a teaching about suffering.
- `don.dw.not-a-death-wish` (held for Mark): no claim that any Donatist set down a rule defining the martyr ideal.

No draft touches a guard about the Jews.

## Last mends
From `claude/overnight-review4`, `review4/verdicts-w1b.jsonl`: W1b-104 and 105 (guard against saying the emperor's policy drove the reception), 156 (stray `[]`), 157 (now minor; both grades kept in the finding; "this crisis"), 159 (the positions line), 161 (three notes).
