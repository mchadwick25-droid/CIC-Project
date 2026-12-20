# ijc full-read fix pass: independent review, round 2 (targeted recheck), part 1

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 saw `2b2fa4e6`; base of the pass `09aa8fc1`. Round 1 file rechecked: `ijc_full_read_review_round1_part1_2026-12-20.md`. Set (`ijc_J1.txt`): ijc.dw.ancient-custom, ijc.dw.baptism-threshold, ijc.dw.bread-made-body, ijc.dw.collections-discipline, ijc.dw.how-we-read, ijc.dw.jesus, ijc.dw.marriage-ranked, ijc.dw.original-sin-transmitted. The fix round changed five of them. It left bread-made-body, collections-discipline and jesus unchanged, as round 1 graded them PASS.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding. All 6 round 1 blocking findings fixed; both round 1 non-blocking findings handled (one applied, one left for the lead as round 1 asked); 0 dates to restore, and none lost.

## Round 1 items and their outcome

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) | ijc.dw.ancient-custom, `text`, `tensions[0]` | yes | Sozomen III.8, npnf202 31256-31263; III.10, 31361-31378; Socrates II.17, 6467-6469; Apol. c. Ar. 35, npnf204 23549-23551 |
| F2 (blocking) | ijc.dw.baptism-threshold, `text`, `tensions[1]`, Confessions entry | yes | source record `ijc.source.augustine-confessions` line 17; entry removed; limit kept soft (rule a) |
| F3 (blocking) | ijc.dw.baptism-threshold, `tensions[0]`, City of God entry | yes (other words) | Paulinus 48, lines 5759-5765; entry removed; locus added to existing Paulinus entry. See finding 1 |
| F4 (blocking) | ijc.dw.marriage-ranked, `text`, Confessions entry | yes | source record line 17; entry removed; limit kept soft |
| F5 (blocking) | ijc.dw.original-sin-transmitted, City of God entry | yes | entry removed; `positions[0]` stands on Leo Ep. LIX.4, npnf212 7397-7400 |
| F6 / R7 (blocking) | ijc.dw.how-we-read, `text`, `not_for[0]` | yes | Eusebius HE III.25, npnf201 17817, 17996, 18016, 18020, 18031 |
| F7 (non-blocking, for lead) | ijc.dw.ancient-custom, De Viris 100 locus | left for lead, as asked | not a finding (item put to the lead) |
| F8 (non-blocking) | ijc.dw.ancient-custom, `text` Hilary span | yes | npnf203 41346-41347, 41352-41353 |
| R3 | ijc.dw.baptism-threshold, "children" not "infants" | yes | Paulinus 48, lines 5762-5765 |
| R5 (optional) | ijc.dw.bread-made-body, `positions[2]` | not applied; optional, graded fair | not a finding |
| R9 (optional) | ijc.dw.how-we-read, 'of one being' | not applied; optional, graded fair | not a finding |
| Part 14 cross-set note | ijc.dw.ancient-custom, "At least one was new" | yes ("new at Milan") | Socrates VI.8, npnf202 17764-17781; Confessions IX.7, npnf101 13770-13775 |
| Dates to restore | none listed | n/a | `git diff 09aa8fc1 1c1f8d56`: "386", "a generation earlier", "in 380 ... fifteen years before his death", "in 325", "A century of councils", "Leo's 449 letter" and every `use_note.years` stand |

R1, R2, R4, R6, R10, R12, R13, R14, R15, R16 were put to the lead or graded sound in round 1. They are not re-raised.

## How each fix reads against its passage

- F1. `text` now ends: "Julius used it in a live dispute, in answer to the Eastern bishops, who had written against him." `tensions[0]`: "Julius claimed Rome's custom in answer to the Eastern bishops, who had written against him." Sozomen III.10 (npnf202 lines 31361-31363): "He replied at the same time to the letter of the bishops who were convened at Antioch, for just then he happened to have received their epistle". Socrates II.17 (lines 6467-6469): "Julius first replied to the bishops who had written to him from Antioch". The Antioch letter was against him: Sozomen III.8 (lines 31272-31274) "expressed their indignation against him ... assailed his transactions as unjust". The custom claim sits in that reply (Apol. c. Ar. 35, npnf204 lines 23549-23551, "the custom has been for word to be written first to us"). This matches the world shape for Julius. The III.10 clause went into the existing Sozomen locus, not a new entry. Its words "violated the laws of the Church" match line 31370 exactly.
- F2, F4. The removed sentences are gone in every field. "We tell less of how it felt", "We tell less of how the crossing felt" and "We tell little of an ordinary marriage from inside the household" keep the softened limits, as rule (a) requires. No sentence anywhere in the five records now tells what Confessions I.11, IX.6 or IX.9 says. `use_note.not_for[0]` of baptism-threshold and `not_for[2]` of marriage-ranked agree with the new text.
- F5. Leo Ep. LIX.4, npnf212 lines 7397-7400: "after the transmission of original sin to their descendants, no one would have escaped the punishment of condemnation, had not the Word become flesh". That carries `positions[0]` as fair synthesis. No spoken field changed.
- F6. "Which books counted as scripture we leave aside here." This no longer denies that any of our books speak of it. `not_for[0]` "a claim about which books counted as scripture" makes no false limit. No Eusebius III entry was added, which keeps rule (b).
- F8. "Jerome says Hilary of Poitiers wrote a book of hymns. Hilary wrote a generation earlier." Jerome (npnf203 lines 41346-41347): "also a book of <i>Hymns and mysteries</i>". The span is no longer in Jerome's mouth.
- Part 14 note. "At least one was new at Milan, and people knew it was new." Socrates VI.8 (npnf202 lines 17772-17780) traces responsive singing to Ignatius, "whence it was transmitted by tradition to all the other churches". Confessions IX.7 (npnf101 lines 13771-13775) and Paulinus 13 tell the singing as new at Milan. The sentence now says no more than that. Nothing in the record says our singing has an origin plainly not apostolic.

## Findings

### 1. NON-BLOCKING. ijc.dw.baptism-threshold, `tensions[0]`: the Paulinus scene loses its frame

Record: "Deferred baptism sat beside the baptism of children in the same church. Paulinus tells of baptized children coming from the font at Easter, who pointed Ambrose out to their parents. So the custom was not one settled practice."

Passage, `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 5759-5766 (Vita 48): "at the hour before daybreak in which he died, his body was carried to the greater church and it was there on the same night in which we kept the vigil of Haster; and many baptized infants as they were coming from the font saw him, so that some said he was sitting on the throne in the sanctuary, while others pointed him out with their fingers to their parents as walking, but the latter, on looking, were unable to see him, because they did not possess clean eyes".

The point the tension needs, baptized children at the Easter font, stands on the passage, and the line is told as Paulinus's account. But the clause "who pointed Ambrose out to their parents" drops that Ambrose had just died and that the parents could not see him. A hearer will picture the living bishop at the font. The clause also makes all the children point, where Paulinus says "others" did. The clause adds nothing to the tension's point.

Fix: "Paulinus tells of baptized children coming from the font at the Easter vigil." Keep the first and last sentences. The locus can stay as it is.

## Self-consistency after the fixes

- ijc.dw.ancient-custom: text, positions, tensions and `not_for` agree. The Damasus line ("Jerome says Damasus wrote verse") claims no shrine, primacy or inscriptions. The Paulinus line in `tensions[1]` agrees with the antiphon shape.
- ijc.dw.baptism-threshold: "Ambrose went from baptism to a bishop's chair in about a week" counts from baptism, which Paulinus 9 (lines 3326-3328, "on being baptized ... on the eighth day was consecrated bishop") supports and the world shape allows. "After Thessalonica, a bishop barred him from the church until he repented" agrees with the penance shape. Sources: four entries, one per source, each with `source_id`, `locus` and the license other ijc entries carry.
- ijc.dw.how-we-read, ijc.dw.marriage-ranked, ijc.dw.original-sin-transmitted: each reads whole without conflict. No duplicate or malformed entry. No new Book 8 citation in any record of the set. No new `ijc.source.auxentius-letter-ulfila` entry.
- No new or changed spoken sentence uses "modern", a scholar's name, a year after 452, "window", "boundary", or archivist wording ("our record", "what survives", "what we hold").
- Unchanged records (bread-made-body, collections-discipline, jesus): read once against the shared shapes. ijc.dw.jesus does not say the Tome "settled" anything or call it "the one Tome". None speaks of Callinicum, Damasus, the women, the vigil, Homoian creeds or Julius.

## Source scope check (rule b), whole set

- Confessions: only IX.7 remains, in ancient-custom and how-we-read. In scope.
- City of God: no entry remains in the set.
- Paulinus: chapters 9, 13 and 48. The source record covers "Ambrose's whole life". In scope.
- Sozomen III.8, III.10, VII.4, VII.25: the source record states no narrower scope.
- Jerome De Viris 100 and 103: 103 in scope; 100 is with the lead (round 1 finding 7).
- Leo Ep. LIX, Leo Sermons III, IX, X, Nicaea Canon 6, Chalcedon Session IV, De Synodis treatise loci, Concerning Widows, Ambrose Ep. LXIII.40, De Mysteriis IX, Theodoret HE I.30, Eusebius Life of Constantine IV.61-64, Athanasius Apol. c. Ar. 35: in scope as round 1 found.
- Nothing in scope was taken out by mistake. The four removed entries were all outside scope, and each removed passage is listed under "Possible widening" in its notes file.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` for the five changed records; `git diff --name-only 2b2fa4e6 1c1f8d56 -- records/ijc`; `git diff 09aa8fc1 1c1f8d56` for every record of the set, filtered for years and spans.
- All eight records read whole at HEAD. The "Round 1 review fixes" section of each of the eight notes files.
- `grep` of every round 1 review part for each record id. Other reviewers named ancient-custom (part 14, Socrates VI.8), baptism-threshold and marriage-ranked (parts 2 and 11, Confessions loci), and jesus (part 9, a demo record not in this set; nothing to change here).
- `work:` lines and scope words of the source records for Paulinus, Sozomen, Jerome De Viris and Leo's letters.
- Passages opened: npnf202 lines 31250-31290 (Sozomen III.8), 31355-31380 (III.10), 6460-6472 (Socrates II.17), 17760-17782 (Socrates VI.8); npnf204 lines 23540-23555 (Apol. c. Ar. 35); Paulinus lines 3300-3330 (ch. 8-9) and 5750-5770 (ch. 48); npnf101 lines 13755-13778 (Confessions IX.7); npnf212 lines 7394-7411 (Leo Ep. LIX.4).
- Only read-only shell commands were run. No git command that changes anything was used.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
