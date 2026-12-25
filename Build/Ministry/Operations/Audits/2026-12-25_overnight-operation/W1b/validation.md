# W1b validation

All commands run from the repository root. No model, key or paid service was used. `run_gates.py` removes the four keys from its environment first.

| Step | Command | Result |
|---|---|---|
| Screen | `python3 W1b/scripts/screen.py W1b/screening.csv` | 412 claim records: gallic 156, don 153, lpc 103 |
| Build candidates | `python3 W1b/scripts/build_candidates.py` | 29 written, 0 failed edits. Each edit is an exact replacement in the current record and must match once. |
| Gates | `python3 W1b/scripts/run_gates.py lpc` (also `don`, `gallic`) | table below |
| New quotations | `python3 W1b/scripts/check_new_quotes.py` | 26 found in a cited file. 6 lines are reported as not found. I read all 6: they are stretches of text between two quotations, not quotations. |

`run_gates.py` runs the engine's own battery (`engine.m1.gates.run_all`, every gate registered in `GATES`) twice per world: once on the unchanged records and once with the candidates laid over them in memory. Nothing under `records/` was written.

| World | Candidates | Findings before | Findings after | New findings |
|---|---|---|---|---|
| lpc | 11 | 56 | 67 | 11, all `status-ready` |
| don | 12 | 239 | 245 | 10, all `status-ready`; 4 readability findings cleared |
| gallic | 6 | 172 | 178 | 6, all `status-ready` |

The `status-ready` findings are expected: a draft may not compile into a package. Records the gate exempts do not raise it, so don shows 10 for 12 candidates.

The gates do not test whether an interpretation is true. They say nothing about the findings themselves.

## What the candidates change besides wording
- `status: draft` and `use_note.status: provisional` on every one.
- `verification_state` and `formation_confidence` are unchanged from the live records. Someone should decide them when a candidate is accepted.
- The note below the front matter is kept as it stands in the live record. Two notes now conflict with their record, and a line under each says so (`don.dw.the-line-we-actually-drew`, `don.dw.who-decides-a-disputed-case`).
- Added notes name evidence that has no source record yet: Jerome and Gennadius on lost Donatist books, Augustine's Breviculus Collationis, and De gestis cum Emerito.
