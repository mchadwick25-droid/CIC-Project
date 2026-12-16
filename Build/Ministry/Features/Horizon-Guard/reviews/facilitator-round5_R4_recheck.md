# Rabbula correction: round 4 recheck

Reviewer: Opus. Date: 2026-12-16.

Cycle reset: Library Decision Log 2026-09-29, "The three-round cap counts from significant new material" (after the sentence cleared at R2, CI's use-note-shape gate required one sentence, which is new material the R1-R2 reviews did not have).

Verdict: PASS

## Scope

A targeted recheck of the round 3 fix only (`facilitator-round5_R3_recheck.md`). The whole of `records/syr/contested_claim/syr.contested.rabbula-peshitta.md` was read again.

Sentence under review, as it now stands in `use_note.means`: "Bishop Rabbula is said to have put the four gospels in place of the one made from them, but he may have spread the Peshitta, not made it."

It matches the round 3 fix word for word.

## Prior findings

**F1 (blocking): resolved.** "He may have spread the Peshitta, not made it" brings back the contested point: did he promote the change or originate it? That is Voobus's view in `held_against`, "a promoter rather than the originator of the shift". The sentence no longer leaves the visitor to guess what follows from the evidence. It does not suggest that Rabbula had no part, or that the displacement itself is in doubt. Both readings are ruled out by `concedes`.

**F2 (minor): resolved.** The comparison "older than him" is gone. The sentence no longer claims anything about the Peshitta's date relative to the man.

**F3 (minor): resolved.** "Spread the Peshitta" comes straight after "put the four gospels in place", so the Peshitta reads as the thing he put in place. The visitor's "something called the Peshitta" now has a plain referent.

## Checks

- **One sentence.** `quote_aware_sentences` counts 1, and `_opens_imperatively` is False. This passes `gate_use_note_shape`.
- **True to `claim`.** "Is said to have" keeps the traditional attribution as traditional. That is what `held_against`'s second item requires.
- **True to `held_against`.** The second clause states Voobus's conclusion. It does not claim more than "predates Rabbula's episcopate".
- **True to `concedes`.** The displacement is stated as something he is said to have done. It is not denied. Only his personal causal role is put in question, which is the record's own scope: "Only the personal causal claim is contested."
- **`not_for`.** The sentence does not say he certainly originated the Peshitta. It does not deny the displacement. It gives no date, so it does not place the transition inside the 200 to 410 window.
- **Facilitator frame.** Filled into PREMISE_CORRECTION_TEXT with the "alone" opening, it reads: "... The view we start from here is this: Bishop Rabbula is said to have put the four gospels in place of the one made from them, but he may have spread the Peshitta, not made it. Some scholars see it another way." This reads cleanly. "Some scholars see it another way" still has a real counter-view to point to: that he made it. The Facilitator's etic register fits.
- **Readability.** Alone: 28 words, FK 9.7, FRE 75.7, no failures. Filled turn: 66 words, FK 5.9, FRE 82.4, no failures. `score_turn` sets `below_floor` on the filled turn. The fixed frame causes that, not this sentence, and the R3 sentence was flagged the same way (FK 6.0). It is not a hard fail, and it does not count as a finding against this record. The sentence runs 28 words, a little past the 25-word guide. Round 3 accepted that, because the added words carry the record's point. This review agrees.
- **Speakability.** `premise.correction_problems(record, 410)` returns `[]`.

## Not in scope, carried forward

Round 3 asked for the syr package to be rebuilt and repinned after this edit. The working tree shows only the record as modified. That rebuild is still outstanding. It is mechanical and does not affect this verdict.
