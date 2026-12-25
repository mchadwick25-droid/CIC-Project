# W1b validation

All commands run from the repository root. No model, key or paid service was used. `run_gates.py` removes the four keys from its environment first.

| Step | Command | Result |
|---|---|---|
| Screen | `python3 W1b/scripts/screen.py W1b/screening.csv` | 412 claim records: gallic 156, don 153, lpc 103 |
| Build candidates | `python3 W1b/scripts/build_candidates.py` | 153 written, 0 failed edits. Each edit is an exact replacement in the current record and must match once. |
| Gates | `python3 W1b/scripts/run_gates.py lpc` (also `don`, `gallic`) | table below |
| New quotations | `python3 W1b/scripts/check_new_quotes.py` | 55 found in a cited file, 49 reported as not found. I read the 49. They are stretches of text between two quotations, my own renderings from Latin (listed below), or real quotations that a footnote or an ellipsis breaks up, which I checked by eye in the source. |

`run_gates.py` runs the engine's own battery (`engine.m1.gates.run_all`, every gate registered in `GATES`) twice per world: once on the unchanged records and once with the candidates laid over them in memory. Nothing under `records/` was written.

| World | Candidates | Findings before | Findings after | New findings |
|---|---|---|---|---|
| lpc | 21 | 56 | 76 | 20, all `status-ready` |
| don | 98 | 239 | 302 | 79 `status-ready`, 2 readability; 18 readability findings cleared |
| gallic | 34 | 172 | 200 | 31, all `status-ready`; 3 readability findings cleared |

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
These need a second Latin reader before any candidate is accepted: Adeodatus at Carthage in 411 (W1b-001); Hilary and Eucherius on Lerins (W1b-025 to 028, 033, 034, 155); the letter of Januarianus (W1b-089 to 093, 107, 128, 154); Emeritus in 418 (W1b-089, 094); Victoria (W1b-032, 129); Prosper and Hilary, Letters 225 and 226 (W1b-087, 088, 136, 137); Faustus (W1b-153).
