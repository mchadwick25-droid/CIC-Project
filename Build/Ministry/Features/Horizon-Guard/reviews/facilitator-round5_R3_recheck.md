# Facilitator texts after rigor round 5, and the Rabbula correction: round 3 recheck

Reviewer: Opus. Date: 2026-12-16. Scope: a targeted recheck of one change since round 2 (`facilitator-round5_R2_recheck.md`). CI's use-note-shape gate (`engine/m1/gates.py`, `gate_use_note_shape`) requires `use_note.means` to be one sentence. The two sentences that passed rounds 1 and 2 were cut to one in `records/syr/contested_claim/syr.contested.rabbula-peshitta.md`. The whole record was read. The new sentence was checked against `claim`, `held_against`, `concedes` and `not_for`, against the syr-19 question ("What do you make of Bishop Rabbula's decision to replace the Diatessaron with something called the Peshitta?"), and inside PREMISE_CORRECTION_TEXT as `_premise_correction_text` fills it. Scores are from `engine.m7.turn_readability.score_turn`; speakability is from `engine.m4.premise.correction_problems`.

Sentence under review: "Bishop Rabbula is said to have put the four gospels in place of the one made from them, but the Peshitta may be older than him." Alone: 26 words, FK 9.5, FRE 73.1. Filled in the correction: FK 6.0. `correction_problems` returns nothing.

Verdict: REVISE

## Findings

**F1 (blocking). The cut dropped what is disputed about Rabbula.** The record contests one thing only, his personal part: did he make the change, or spread one already under way? `held_against` gives Voobus's view, "a promoter rather than the originator of the shift". The two passed sentences carried that as "so he may have spread it rather than made it". The new sentence keeps the evidence ("the Peshitta may be older than him") and drops the conclusion. A visitor is left to infer what follows. One plain reading is that Rabbula had no part at all. Another is that the change itself is in doubt. The record's `concedes` rules out both: the displacement is real, and it becomes visible in his time as bishop. The rigor readers flagged the same risk on syr-19: "the visitor may think the replacement itself is in doubt". So the sentence no longer says plainly what is in question, and that was the reason for the rewrite. "Spread rather than made" is the part that mattered most, and it has to come back.

**F2 (minor, fixed by the same rewrite). "Older than him" claims more than the record holds.** `held_against` says the Peshitta's composition "predates Rabbula's episcopate" (he became bishop about 411/412). "Older than him" literally means older than the man, who was born decades earlier. Hearers will often take it loosely, but this is a source-fidelity project. The fix below drops the comparison and states Voobus's conclusion instead, which is exactly what the record holds.

**F3 (minor, fixed by the same rewrite). The four gospels are not plainly tied to the Peshitta.** The first clause speaks of "the four gospels". The second speaks of "the Peshitta". Nothing says they are the same thing, and the visitor called it "something called the Peshitta". In the fix, the second clause says what Rabbula may have spread. Coming straight after the four gospels he "put in place", that ties the two together.

**Checks that pass, for the current sentence and the fix alike.**
- `claim`: "is said to have" keeps the attribution traditional, as `held_against`'s second item requires.
- `not_for`: neither says Rabbula certainly originated the Peshitta. Neither denies the displacement. Neither dates it, so neither places it inside the 200 to 410 window.
- Losing the date "in the early 400s" costs nothing that matters. The Facilitator speaks from outside every tradition. A missing date cannot breach the third `not_for` item, and the date was not what made the correction answer syr-19.
- "The one made from them" is clear inside the frame. "One" takes "gospel" from the noun just before it. The visitor has just named the Diatessaron, so the referent is easy to find. "The one gospel made from them" would be fuller, but it pushes the fix to FK 10.4.
- The frame's closing "Some scholars see it another way" still has a real counter-view to point to: that Rabbula made it.

## Fix

Replace `use_note.means` with this exact sentence:

"Bishop Rabbula is said to have put the four gospels in place of the one made from them, but he may have spread the Peshitta, not made it."

Scores: alone, 28 words, FK 9.7, FRE 75.7. Filled in PREMISE_CORRECTION_TEXT ("alone" opening), FK 5.9. `correction_problems(record, 410)` returns nothing: it passes the reading bar and shows no horizon breach. It is one sentence and does not open as an instruction, so it passes use-note-shape. It is 28 words, a little past the writing standard's 25-word guide. The current sentence is 26. The two added words carry the point the record exists to make.

After the edit, rebuild and repin the syr package, as for the round 1 rewrite.
