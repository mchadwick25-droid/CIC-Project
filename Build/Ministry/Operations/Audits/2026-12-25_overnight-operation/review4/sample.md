# Sample

- **Serious findings:** all of them. W1e has 1 blocking and 35 major; W1d has 3 blocking and 38 major. Both are under 40 major, so no sampling was needed.
- **Controls:** 12 from each `examined-correct.jsonl`. Python `random.Random(20261225).sample(sorted(items), 12)`, run separately for each worker.
- **Minor findings:** the same seed, `sample(sorted(ids), 7)` for W1e and `sample(sorted(ids), 5)` for W1d.
- **Order of reading:** the record and the cited lines first, then the worker's reasoning and the change to the record. For most findings these were two separate steps. Titles and line numbers were seen first.
- **Guards:** a script compared `claim_guards` and `use_note.not_for` in every candidate with the original.
- **Combined rate:** W1c's random sample held 36 records from ijc, hal and pahc and 24 from rzg and witt. After the second review 9 of the 60 are serious. 9 + 28 + 27 = 64, and 60 + 133 + 122 = 315. The missed fault in `witt.term.images` is not in these numbers.
