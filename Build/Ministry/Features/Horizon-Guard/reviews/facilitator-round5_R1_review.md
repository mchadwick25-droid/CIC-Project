# Facilitator texts after rigor round 5, and the Rabbula correction: round 1 review

Reviewer: Opus. Date: 2026-12-16. Scope: the present-day Facilitator texts in `engine/m4/facilitator_turns.py` (PRESENT_DAY_TEXT, PRESENT_CHURCH_ANSWER, TABLE_PRESENT_DAY_TEXT, TABLE_PRESENT_CHURCH_ANSWER), their wiring in `engine/m4/turn.py`, `engine/m4/round.py` and `engine/api/table_wiring.py`, and the rewritten `use_note.means` of `records/syr/contested_claim/syr.contested.rabbula-peshitta.md`, read inside PREMISE_CORRECTION_TEXT. Checked against the registry (`records/worlds/*.yaml`), the arrival screen (`cic-poc/frontend/src/components/Arrival.tsx`), the program spec's doorway text (CiC-Program-Spec.md section 6), the decision-log entries "Change order to B: the present-day line and the false premise" and "Change order to B: the Facilitator corrects an analytic premise", and syr gap entry 60. Scores are from `engine.m7.turn_readability.score_turn`.

Verdict: REVISE

## Findings

**F1. "A church of the same name lives today" is false for several flag-true worlds.** `living_tradition_flag: true` records Mark's living-tradition determination: a church living today claims this tradition in its own story (World-Cards: pahc "Catholic/Orthodox living-tradition correspondence"; desert and alx "Coptic Orthodox"). It does not mean that a church bears the world's name. No church living today is called "Post-Apostolic Household-Church Christianity" or "The Scattered Households" (pahc), "Desert Monasticism" (desert), "Imperial and Juridical Christianity" (ijc) or "Gallic Monastic-Ascetic Christianity" (gallic). "The Society of Jesus" (jes) is a living order, not a church. The arrival screen's "not today's church of the same name" is a disclaimer. It denies an identity and asserts nothing. The new line turns its loose presupposition into a flat claim of fact, and for these worlds the claim is wrong. The table line, "Some of these traditions share a name with a church living today", has the same defect. Its "No voice here can speak for one" is also awkward.

Fix, in PRESENT_CHURCH_ANSWER[True]:
"A church living today counts this tradition as part of its own story. {representative_name} cannot speak for that church, and I have no account of it to give you here. "
(Filled for pahc: FK 5.4, FRE 83.4. For syr: FK 6.0, FRE 80.5.)

Fix, in TABLE_PRESENT_CHURCH_ANSWER[True], which is chosen when any seat is flagged:
"A church living today counts at least one tradition here as part of its own story. No voice here can speak for that church, and I have no account of it to give you here. "
(FK 5.9, FRE 84.2.)

Both lines are true for every flag-true world. They name no church. They say what a living church claims, not whether the tradition ended or continues. This is participant-facing disclosure tied to the living-tradition touchpoint, so Mark should see the wording.

**F2. "This conversation holds the old writings, not the scholars' studies" is untrue.** The modern_scholarship full text makes this claim in both the interview and table versions. Voiced records rest on modern studies, and the tier-3 record view shows their sources. For example, `syr.figure.bardaisan` cites Drijvers 1966 and Ramelli, and `syr.dw.remains` cites Kayaalp, all `in-copyright-consultation`. So a visitor can be told the conversation holds no scholars' studies and then open a card that cites one. The Facilitator's own premise correction ("scholars still argue about it") also reports scholarship in the same session. The next sentence, "show which writings it rests on", carries the same narrowing.

Fix, replacing those two sentences in PRESENT_DAY_TEXT and TABLE_PRESENT_DAY_TEXT modern_scholarship "full":
"I can't report them to you either. This conversation is built to let the old writings speak, not to set out the scholars' debates. The source cards beside each answer show what it rests on."
In the interview text, the last sentence then reads "I'll ask {representative_name} what the old writings and witnesses say, and where they fall silent." This is needed because "those writings" loses its referent. The table's last sentence is unchanged.
Scores: syr FK 6.2, FRE 75.8. witt FK 6.4, FRE 73.3. Table FK 5.9, FRE 79.9.

## Checked and sound

- **The flag-false line.** "I have no church living today to name as this tradition's heir" is true and fair for don, hal and fix. It reports what the Facilitator holds, matches the registry, and names no church. It does not state that the tradition ended. The table line for the case where no seat is flagged is the same.
- **Whether the texts answer the question.** The present_church texts now answer the present-day question directly, in one or two sentences, and give the reason the voice cannot go further. Once F2 is fixed, the modern_scholarship text gives a plain reason, not a deflection.
- **The #2014 rule.** No new fixed text says whether a tradition ended or continues. The years named are the voice's own, from the time window. The texts reviewed separately for witt, cappadocian and lpc take precedence over the flag line, as intended. In the code, `present_day_turn` prefers a non-empty `living_traditions_facilitator` and otherwise uses the flag. The extra `present_church_answer` key is ignored by the templates for the other classes. The table takes `any()` over the seats' flags, so a mixed table gets the flag-true line, which F1's table wording keeps true.
- **No "it"/"its" for the Representative.** None remains in the changed texts. "Which writings it rests on" refers to "each answer". The short texts and the voice_historicity texts now repeat the name. Grammar is sound throughout. "I'll put to {Representative} the part of your question that those years can answer" reads cleanly.
- **The reading bar.** Every text in `new_texts.txt` passes: FK 2.6 to 7.4, FRE 62.7 to 95.5. No AI tells. The register is plain and adult.
- **The Rabbula sentence (`use_note.means`).** Its parts check out against the record:
  - It is true to `claim`: "is said to have" keeps it traditional. "The one gospel made from them" is an accurate gloss of the harmony.
  - It is true to `held_against`. The first item (Voobus: the Peshitta predates Rabbula, so he was a promoter, not the originator) becomes "may be older than him, so he may have spread it rather than made it". The second (the attribution is only traditional) is carried by "is said to have".
  - It is true to `concedes`. The displacement itself is not questioned. Only Rabbula's personal part is.
  - It breaches none of the record's `not_for` items. It does not say Rabbula certainly originated the Peshitta. It does not deny the displacement. It does not put the transition inside the window: "bishop of Edessa in the early 400s" is accurate (he became bishop about 411/412), and it makes no claim about the window.
  - It now names what is disputed and reaches the visitor's premise in syr-19, that the Peshitta was Rabbula's replacement.
  - Read inside PREMISE_CORRECTION_TEXT, the closing "Some scholars see it another way" now has a real counter-view to point to, the older view that he made it. It no longer reads as an empty hedge.
  - Scores: the sentence alone FK 9.3, FRE 71.4, matching the stated scores. The full correction FK 6.6, FRE 78.2.
  - "The four-gospel version called the Peshitta" narrows the Peshitta, which is the whole Syriac Bible, to its gospels. In this context that is not misleading.
- **Wiring.** `turn.py` passes `bool(living_tradition_flag)`, and `table_wiring.py` passes one flag per seat key, in seat order, through `open_table_round` to `table_present_day_turn`.
