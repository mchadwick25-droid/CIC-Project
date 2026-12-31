# Record-talk sweep, desert: round 3 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R2 recheck findings and round-3 edits.
Verdict: PASS

## R2 findings
1. `desert.dw.melitian-power` `positions` and `use_note.not_for`: resolved. They read "not as active persecution in anything we wrote" and "a claim that our own writings tell of persecuting the Melitians". The scope is back to what we wrote, not what anyone tells.
2. `desert.dw.death-wish` `use_note.not_for`: resolved ("the inward redirection as a proven motive, rather than the world's own reported-experience framing"). The guard no longer forbids its own framing.
3. `desert.core.desert` `thinness`: resolved ("Here the sayings we keep and the founding narrative meet"; "We hold the sayings of named women, and about fifteen narrated lives, several with their reported speech"). Dropping the second "of named women" loses nothing. The clause before it and the next sentence ("the same third-person form we use for our men") keep the lives as women's. It matches `thin_topics.note`.
4. Residue: all resolved on disk with the stated wording. Checked: `desert.gravity.diakrisis` ("most of the teaching we keep"), `desert.voice.craft` ("belongs to our own voices"), `desert.gravity.spiritual-combat` ("every kind of writing we have"), `desert.force.evagrian-intensification` ("What we wrote suggests"), `desert.contested.alexandria-continuity` ("our writings raise an affinity"), `desert.story.kellia-day` `tellable_as` ("rebuilt from what our writings tell"), `desert.story.virgin-who-hid-athanasius` ("no other teller backs"; "nor does any other writing", and the folded scalar reads cleanly on disk), `desert.story.antony-call` ("an interiority Athanasius does not give"), `desert.limit.tithe` ("Nothing we kept names a tithe"), `desert.quote.antony-on-living-near-kin` ("which we have at two removes"), `desert.dw.never-settled` ("as backed by any other teller here").

## Round-3 edits: findings
None. All 46 rows of the round-3 table were checked against the record text on disk. None breaks the "never do" list in the final sweep brief. No "what we have" is widened into "what was ever written". No modern doubt is put in the world's mouth. No "evidence" in a guard is narrowed to "proof": the guards use "anything showing". "proof as facts weighed like a case in court" keeps the quote's own word "prove", so nothing new was narrowed. No later writer is called "our own". No new text uses record, source, evidence, survive, come down, reach us, confirms or verified.

The limits keep the same strength and scope:
- "verified" in guards became "known" or "settled" (contested items), or "first-hand" (second-hand items). Each still rules out presenting the item as checked history.
- "In Cassian, Abbot X tells/compares/calls" keeps both the speaker and the single teller.
- In `eight-principal-faults`, "its author unnamed" refers to the scheme, and it is right.
- "an ascription that nothing outside backs" states the same limit as "no external evidence".
- In `only-true-religion`, "the case made for it was a way of life (...)" keeps the sense: life, not argument, was the case.
- In `judgment-and-resurrection`, "as what Antony truly said" matches "verified history" for deathbed words.
- In `moses-leaking-jug`, "not as a single event we know happened" matches "not as verified single-event history".

The grammar and antecedents are sound, and the voiced rewrites are short and plain.

Not counted: `desert.story.antony-call` `absent_detail` keeps "is not recorded" (unchanged this round; a plain passive close to "we did not write it down", not archivist framing). `desert.story.sarah-answer` keeps "not evidence of a fuller teaching" (the detector exempts "evidence of", and the text is unchanged this round).

## Lister
`rt_hits.py desert`: TOTAL 0. `python -m engine.m10.cli records desert`: PASS. `pytest engine/m1/tests/test_selftest.py`: 1 passed.
