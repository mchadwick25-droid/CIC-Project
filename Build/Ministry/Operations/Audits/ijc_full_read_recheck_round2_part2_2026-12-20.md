# ijc full-read fix pass: independent recheck, round 2, part 2

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 state `2b2fa4e6`, base `09aa8fc1`. Round 1 file: `ijc_full_read_review_round1_part2_2026-12-20.md`. Set (assignment `ijc_J2.txt`): ijc.dw.received-not-seen, ijc.dw.record-under-question, ijc.dw.room-for-hesitation, ijc.dw.women-authority-cost, ijc.term.basilica, ijc.term.communio, ijc.term.concilium, ijc.term.haeresis. The fix round changed seven of them; ijc.term.communio is unchanged since `2b2fa4e6`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 8 of 8 round 1 findings fixed or rightly left; 0 dates to restore, 0 missing)

## Round 1 findings, rulings and dates

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | Blocking: Confessions VI.4.6 and VII.19.25 entry outside scope | room-for-hesitation | yes | Entry removed. `records/ijc/source/ijc.source.augustine-confessions.md` scope "Book 9 ch. 7 and Book 8 ONLY". Softened limit in text, tensions[1] and not_for[0] kept under rule (a). Passages listed in the notes under "Possible widening for the project lead" (npnf101 lines 9077, 11390-11392). |
| 2 | Blocking: "what we hold" in positions[2] | record-under-question | yes | Now "The shape of what we tell is itself a sign of who held power". Same fault fixed in not_for[0] ("what we kept" to "what we tell"). |
| 3 | Non-blocking: Ambrose dropped as a teller of Justina | women-authority-cost | yes, with a new wording point | tensions[0] now names Ambrose. npnf210 lines 41637-41672. See finding 1 below. |
| 4 | Non-blocking: 318 and 150 told as a headcount | concilium | yes | Now "We spoke of the 318 fathers at Nicaea and the 150 at Constantinople." npnf214 lines 20127-20129, "the exposition of the 318 fathers assembled at Nice and with the decrees of the 150 fathers afterwards assembled in the royal city". |
| 5 | Non-blocking: "long porticos" outside the locus | basilica | yes | Locus now "III.35-37 (npnf201 lines 65097-65145)". Line 65100 "porticos of great length"; lines 65131-65138 "two porticos on each side ... corresponding in length with the church itself ... supported by columns of great size". |
| 6 | Non-blocking: Sozomen VII.7 is the weaker locus | haeresis | yes | Clause now "VII.5 (npnf202 lines 40668-40683)". Lines 40668-40670 "The emperor sent to command Demophilus to conform to the doctrines of Nicæa ... or else to vacate the churches"; lines 40683-40684 "When Demophilus and his followers had quitted the church". |
| 7 | Non-blocking, no fix asked: Sozomen IX.10 church of Peter | basilica | rightly left | Optional point that would add a claim; listed for the lead in the notes. |
| 8 | Notes only: Homoian documents | record-under-question | yes | Notes line corrected and marked; spoken "we know mostly from its enemies' histories" unchanged and true. |
| R | Rulings (Nicaea date, theodoret-he entry, "For decades afterward", Hilary locus, `years.from: 386`, divergence_note, "Milan in 386", canon_cells, translational "modern", De Virginibus, council years, "from 325") | various | left, as ruled | Each is for the lead or kept by ruling. None asked a change. |
| Ext | Part 10: women-authority-cost locus named the editor's chronology | women-authority-cost | yes | Clause "the volume's chronology for 386, entry on Justina" removed. No spoken line rested on it alone: Augustine IX.7.15 and Sozomen VII.13 name Justina (entries kept). License line untouched. |
| Ext | Part 11: same Confessions entry in room-for-hesitation | room-for-hesitation | yes | Same as item 1. |
| D | Dates to restore | all | none listed | `git diff 09aa8fc1 1c1f8d56`: "Milan in 386", "Nicaea (325), Constantinople (381), Ephesus (431), Chalcedon (451)", "from 325", "nearly three hundred years after Jesus", "For decades afterward", `years.from: 386` all stand. No two dates in the set contradict. |

## Findings

### 1. NON-BLOCKING. ijc.dw.women-authority-cost, `tensions[0]`: "a woman" where Ambrose writes "women"

Record words: "For Justina it is Ambrose, who blames a woman without naming her, then Augustine and later tellers."

Passage: `cic/texts/npnf210_ambrose-select-works-letters.xml`, Ep. XX.17, lines 41641-41642: "we know that those temptations are more severe which arise through women"; Ep. XX.18, lines 41662-41670: "Why should I relate that Jezebel, ... also persecuted Elisha ... or that Herodias caused John the Baptist to be slain? Individuals persecuted individuals; ... Of women change follows on change, their hatreds alternate".

Why: Ambrose speaks of women in the plural. Jezebel and Herodias point toward one royal woman, so the singular is a fair reading, but it says a little more than his words. The record's not_for[2] ("a claim that Ambrose's own letter names Justina") stays true either way. Round 1 proposed this wording; the fixer applied it as worded.

Minimal fix: "For Justina it is Ambrose, who speaks against women without naming one, then Augustine and later tellers."

## Checks on every new or changed sentence

- received-not-seen, tensions[1]: "in this window" to "in our years". No claim changed. Pass.
- record-under-question, positions[2] and not_for[0]: see items 2 above. Pass.
- room-for-hesitation: only the out-of-scope entry removed. No remaining sentence rests on Confessions. The limit "A private believer's quiet doubt we seldom hear" stays, as rule (a) asks. Pass.
- women-authority-cost, text: "Two cases from our own account" to "Two of the women we tell of". Matches the women shape. Leo's collection prints Galla Placidia's own letter (npnf212 lines 7195-7198, LVI "subjoined"), so the old words could mislead; the new ones do not. tensions[0] speaks of these two women only. Pulcheria's Ep. LXXVII is printed only as the editor's summary (npnf212 lines 7908-7919), so "We cannot give you either one's own voice" stays true. Pass, apart from finding 1.
- women-authority-cost, `ambrose-epistles` locus: new clause "Ep. XX.17-18 (npnf210 lines 41637-41672)". Paragraph 17 opens at line 41638; the words the tension rests on end at line 41670 ("Of women change follows on change"), inside the range. Paragraph 18 itself runs on to line 41674, so "41637-41674" would be exact, but nothing cited falls outside. Ep. XX is in the source record's list. Pass.
- basilica, informational: split into two sentences, "this window" to "our years". "Who held such a building could become the whole contest" keeps the old sense. Date kept. Pass.
- concilium, informational: item 4. "We spoke of" is the council's own speech in Session IV. Pass.
- haeresis, locus: item 6. The sentence it backs ("found their see declared empty") was ruled supported in round 1 and is not changed. translational: "this window" to "our years". Pass.

## Whole-record reads after the fixes

All seven changed records read whole. No record now contradicts itself. No spoken field in the set says "window", "boundary" of our years, "our record", "what survives", "evidence", "what we hold", "what we kept", "scholar" or "come down". "modern" stands only in basilica `senses.translational` and concilium `false_friend`, both left by the brief. No new spoken sentence tells of anything after 452.

`sources` in all eight: no duplicate entry; every entry has `source_id` and `locus`; no license line moved or changed in this round; no new entry for `ijc.source.auxentius-letter-ulfila`. No Confessions locus outside "Book 9 ch. 7" remains in the set (record-under-question IX.7.15; women-authority-cost IX.7.15). No Book 8 locus in the set. No telling in the set.

Source scope, rule (b), across the set: Leo letters cited are LXXX, XCV, CV (not XVI); Ambrose epistles cited are XX and LI (not LVII); Chalcedon citations are Sessions II, IV, XVI and canons (not Percival's preface); Theodoret is cited from the History (II.17, V.10-11). Nothing in scope was removed apart from the editor's chronology clause, which was never a passage of the letters.

## Not findings (noted for the lead)

- record-under-question, positions[2], first clause "what was kept leans toward the side that kept it", and text "nearly all of it was kept by the winners": round 1 kept this wording and the fix round did not touch it. It is the substance of the record (who kept the writings). If the lead reads "what was kept" as archivist wording under the ruling of 2026-12-16, a form such as "what was handed on leans toward the side that handed it on" would follow it.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` and `git diff 09aa8fc1 1c1f8d56` for all eight records; `git diff --name-only 2b2fa4e6 1c1f8d56 -- records/ijc`.
- Each record read whole at `1c1f8d56`, with a script check for duplicate entries and entries without a locus.
- Each record's notes file, section "Round 1 review fixes", in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- `grep` of all sixteen round 1 review files for each record id (parts 10 and 11 name records of this set).
- Passages opened: npnf210 lines 41627-41674 (Ambrose Ep. XX.16-18); npnf201 lines 65095-65145 (Vita Constantini III.35-37); npnf202 lines 40665-40685 (Sozomen VII.5); npnf214 lines 20125-20130 (Chalcedon Session IV); npnf212 lines 7190-7200 and 7905-7925 (Leo, Galla Placidia's letter and Pulcheria's Ep. LXXVII), and every "Pulcheria" line in npnf212.
- Spoken fields of the set for "window", "boundary", "record", "survive", "evidence", "we hold", "we kept", "scholar", "modern", "our sources", "come down", and for the shared shapes (Damasus, vigil, Julius, Tome, penance, Callinicum, antiphon, Galla, deaconess, "stopped hunting", Book 8).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
