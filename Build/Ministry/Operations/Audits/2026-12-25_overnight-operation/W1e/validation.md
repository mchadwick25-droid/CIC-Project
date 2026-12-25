# Validation of the W1e candidates

**Gates.** `validate.py <world>` lays the candidates over a copy of the records in memory and runs every gate in `engine.m1.gates.run_all`. No record on disk changes and no model is called. It also lays W1c's source candidates, because several W1e candidates cite them.

    env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY python3 Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1e/validate.py rzg

| World | Laid over | Findings before | Findings after | Expected, for draft status | New faults |
|---|---|---|---|---|---|
| rzg | 24 (22 W1e, 2 W1c sources) | 31 | 49 | 18 | 0 |
| witt | 30 (26 W1e, 4 W1c sources) | 106 | 129 | 23 | 0 |

The only entries under "new" are reading scores that have changed. `rzg.force.selective-reception-four-descendant-traditions` goes from grade 19.4 to 14.3, and the formation logic of `witt.core.witt` from 17.0 to 14.6. Both are still above the ceiling of 10.

**W1c's sources are needed.** Candidates that cite `rzg.source.kidd-documents-zurich-1524-1525`, `rzg.source.kidd-documents-geneva-1534-1535`, `witt.source.small-catechism-preface-jacobs`, `witt.source.luther-preface-to-the-visitors-1528`, `witt.source.reu-augsburg-collection` or `witt.source.reichstagsakten-worms-1521` should be taken only with those records from W1c. The candidates that cite `witt.source.book-of-concord` need that record corrected first (W1c-062): it still describes only the edition of 2000.

**Quoted passages.** `check_passages.py` finds every `source_passage` in the file and near the lines its finding names. Problems: 0.

**Guards.** `guard_check.py` lists every guard added or reworded. In `candidates/`, eight are added and five reworded. None is dropped. The four files in `on-hold/` are not laid over or counted.

**Review.** `review4_verdicts.json` holds the fourth reviewer's verdict on each finding checked. `write_findings.py` uses the reviewer's grade as `severity` and keeps the first one as `first_severity`.

**To rebuild**, from the repository root: `build_candidates.py rzg`, `build_candidates.py witt`, `write_findings.py`, then the checks above.

**What this does not show.** The gates test shape, reading level and links. They do not test whether a claim is true.
