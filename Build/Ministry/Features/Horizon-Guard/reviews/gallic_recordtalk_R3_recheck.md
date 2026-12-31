# Record-talk sweep, gallic: round 3 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R2 recheck findings and round-3 edits.
Verdict: PASS

## R2 findings
1. `gallic.quote.sulpitius-on-the-secular-judge-in-an-ecclesiastical-cause` `use_note.not_for`: resolved ("the Dialogues' Treves account as backed by any other teller, when both come from the same author").
2. `gallic.quote.martin-kept-the-virtues-of-a-monk` `use_note.not_for`: resolved ("a report from anyone but his admiring biographer, rather than that biographer's summary judgment").

Not findings: the `tensions` ("our record") and `held_against` ("survives") fields that R2 noted are not voiced, according to the gate's field registry. "an independent traveler's judgment" (postumianus) stays, as R2 ruled.

## Round-3 edits: findings
None. All 27 rows of the round-3 table were checked against the record text on disk. None breaks the "never do" list in the final sweep brief:
- Guards use "anything showing", never "proof".
- "verified" became "known to have happened" or "first-hand". `pope-stephen` keeps "which we have only through Vincent's and Cyprian's citations".
- "corroborated outside Sulpitius's own writings" became "an event told in any writing outside Sulpitius's own". It has the same scope.
- "record" as account became "account" (eyewitness account, word-for-word account, account of Benjamin's later life).
- "surviving" for people who outlived the sacks became "the men of rank left in Trier" and "the notables left in it". The antecedent is "a repeatedly sacked city", and the fact is the same.
- "In Sulpitius, Martin ... tells" and "In Cassian, Germanus argues" keep the one teller.
- "Cassian gives both answers" and "Tours tells of Martin's fasts" / "The north tells of common property" keep the same limits.
- `voice.craft` drops the project word "record" and is sound.

The paraphrases of Vita XI in `force.legitimacy-by-reception` and `quote.no-steady-tradition-from-antiquity` now read "had been handed down from antiquity". That is outside the quotation marks and has the same sense. The verbatim "come down from antiquity" stays inside the quoted texts and loci, where it is in-world. No new text uses record, source, evidence, survive, come down, reach us, confirms or verified. The grammar and the YAML on disk are sound.

## Lister
`rt_hits.py gallic`: TOTAL 0. The round-3 false hit (`gallic.term.the-fathers-elders`, Sulpitius's quoted "had come down from antiquity") no longer appears, because the detector now exempts it. I agree that it is an in-world use. `python -m engine.m10.cli records gallic`: PASS. `pytest engine/m1/tests/test_selftest.py`: 1 passed.
