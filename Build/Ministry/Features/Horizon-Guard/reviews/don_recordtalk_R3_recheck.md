# Record-talk sweep, don: round 3 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R2 findings and round-3 edits.
Verdict: REVISE

## R2 findings
1. `don.core.donatism` `thinness`: resolved with the R2 wording.
2. `don.contested.circumcellion-agonistici` and `-character` `use_note.means`: resolved ("told outside the books written against them").
3. `don.dw.written-by-our-opponents` `positions`: resolved.
4. `don.core.donatism` `thin_topics.note`: resolved. It matches the cautions and `thinness`.
5. `don.dw.who-jesus-was-among-us` `positions`: resolved, and it now reads plainly.
6. "confirms" in death-wish, not-a-death-wish and the two refusal gravities: resolved ("shows only that they existed", "tells of the legal moves"). The two circumcellion-agonistici gravity sentences now read "no writing we hold backs it" and "no other teller backs it". Both keep the limit.
7. Residue: every listed line is applied as the R2 wording gave it. Guards now use the "told by anyone but ..." form. `woman-authority` now has "has written of that agency, whatever he meant to do".

## Round-3 edits: findings
1. `don.story.lucilla-consecration-dispute` `absent_detail` (voiced, evidence rider): round 3 rewrote the first clause of this sentence but left archivist wording in the second clause. Current: "not something anyone else tells; no Donatist-authored account of these specific events can be shown to confirm or correct it." "confirm" is the evidence-grading verb that R2 finding 6 rejected, and the never-do list bars it. "Donatist-authored account" is an archivist label; it also has the voice name its own people in the third person. Fix: "not something anyone else tells; no account of ours tells these events, to back it or to set it right."

Every other round-3 change is sound. I re-read each changed sentence on disk against the diff and the never-do list. "any second tally backs the figure" and "anyone but those who wrote against them tells ..." keep the single-witness limit. "our texts tell the events as they happened" keeps the formation-ideal guard. "decisive sign" / "not a sign" keep the claims' strength. "living eyewitness memory", "the formal wording", "the notary's account", "The acts ... show", "gives family-level grief" and "stood in the same writings" keep the facts. "Petilian's words state it" and "told by anyone but Augustine, in his refutation" keep the source. None of these widens "what we have" into "what was written", puts a modern doubt in the voice's mouth, or narrows "evidence" to "proof". None uses a barred word. YAML front matter parses for every don record.

## Residue the lister still misses (pre-existing, not edited in any round)
These are not round-3 edits and no earlier review named them, so I do not count them toward the verdict. They are archivist or evidence-grading uses in voiced text or guards, of the same kind the sweep fixed elsewhere. The caller should decide whether to fix them or widen the detector:
- `don.dw.walking-to-one-font` `positions`: "the one preserved instance of the door being wider" ("preserved" is not in the detector). Fix: "the one case we can show of the door being wider".
- `don.story.macrobius-letter` `absent_detail`: "no independent notice of the deaths". Fix: "no word of the deaths from anyone else".
- `don.figure.augustine` `bridge_line`: "He preserved more of our own arguments than anyone else did". Fix: "He kept more of our own arguments than anyone else did".
- `don.figure.optatus-of-milevis` `bridge_line`: "Almost everything anyone knows about how the division began comes through the book he wrote". This is a look-back on how the story was handed on. Fix: "Almost everything we can tell you about how the division began comes from the book he wrote".
- Guards: `don.contested.circumcellion-agonistici` and `don.gravity.circumcellion-agonistici` ("anyone but Augustine confirms"; R1 passed these); `don.dw.not-a-death-wish` ("the martyr texts record how Donatists actually behaved"); and `don.story.conference-of-carthage-411` ("the transcript records the court's verdict"). Fix: "gives", "tell", "holds".

Not findings: "same record" in the `tensions` of `don.witness.refusal-and-recourse` (an unvoiced field) and in the `modern_lens_note` of `don.quote.the-shores-are-covered`. Also "whatever it meant to do" in `don.dw.hypocrites-and-those-who-left`, a round-2 line that has "it" where its twin in woman-authority now has "he". The phrase still reads, but the caller may wish to match it.

## Lister
`rt_hits.py don`: TOTAL 0. `python -m engine.m10.cli records don`: PASS. `engine/m1/tests/test_selftest.py`: 1 passed. The drafter reports no false hits left, and that is correct. A wider scan (preserved, independent, confirm, record as a verb) found the residue above.
