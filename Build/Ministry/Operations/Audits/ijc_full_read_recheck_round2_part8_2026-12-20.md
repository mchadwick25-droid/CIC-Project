# ijc full-read fix pass: independent review, round 2 (targeted recheck), part 8

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 saw `2b2fa4e6`; base of the pass `09aa8fc1`.
Set (from `ijc_J8.txt`): `ijc.story.emperor-builds-another-basilica`, `ijc.story.emperor-penance`, `ijc.story.eutropius-at-the-altar`, `ijc.story.letter-that-outranked-a-council`, `ijc.story.tome-that-would-not-bend`, `ijc.story.vigil-in-basilica`, `ijc.story.vision-and-alliance`, `ijc.demo.argued-about`.

The fix round changed four of these records (`emperor-penance`, `eutropius-at-the-altar`, `letter-that-outranked-a-council`, `vigil-in-basilica`). The other four are unchanged between `2b2fa4e6` and `1c1f8d56`.

VERDICT: PASS (0 blocking, 0 non-blocking; 3 of 3 round 1 blocking findings fixed; 0 dates to restore)

## Round 1 items and how they stand

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 (blocking) | letter-that-outranked-a-council | `sources` entry for Eusebius HE V.24, outside the source record's scope | yes | Entry gone from `sources`. Source record line 17: "Books VIII-X ... earlier books used only as background". Corrected ranking kept in `text`, `tellable_as`, `use_note.means`, `modern_contrast` (rule a). V.24 and VII.5 listed in the notes under "Possible widening for the project lead". |
| R1-2 (blocking) | eutropius-at-the-altar | `telling` "Later he was executed." (ambiguous "he") | yes | `telling` now ends "Later Eutropius was executed." One word changed in the recording, no more. Socrates VI.5, npnf202 lines 17361-17362, "Eutropius, though bearing the consulate, was decapitated"; Sozomen VIII.7, lines 43137-43138, "Eutropius soon after paid the penalty of his impious plan, and was beheaded". `text` agrees. |
| R1-3 (blocking) | emperor-penance | `absent_detail` "we know only as these later tellers give it" (too narrow) | yes | Now "Theodosius's own inward state we know only through what others wrote of him." True of every witness: Ambrose Ep. LI.6, npnf210 lines 44077-44079 ("that which you yourself show by revoking it too late you consider to be grave"); Paulinus 24, lines 4369-4371 ("he so took it to heart that he did not scorn public penance"); Augustine, City of God V.26, npnf102 lines 11211-11217. None is Theodosius's own word. |
| R1-4 (non-blocking) | letter-that-outranked-a-council | `absent_detail`, gist of the Eastern letter heard as the voice's own claims | yes | Now "Their letter granted Rome honor as the school of the apostles. It said the East should not take second place. It said Julius had insulted their synod." Sozomen III.8, npnf202 lines 31264-31275: "the Church of Rome was entitled to universal honor, because it was the school of the apostles"; "the second place in point of honor ought not to be assigned to them"; "expressed their indignation against him for having insulted their Synod". Each sentence now has the letter as its subject. |
| R1-5 (non-blocking, optional) | emperor-penance | add Paulinus 24 as a teller | declined | Declined as an optional point that would add a claim and a `sources` entry; the brief allows that. No sentence says "only" Sozomen and Theodoret, so the record does not deny Paulinus 24 or City of God V.26 (the shared penance shape). Not a finding. |
| R1-6 (non-blocking, notes) | argued-about | notes named Socrates II.40 for lines 9534-9566 | yes | Notes now correct it to II.41 (chapter heading line 9485; lines 9521-9525 "these confirmed the creed read at Ariminum"). No record change, as asked. |
| Ruling | tome-that-would-not-bend | force-record `sources` entry, locus "known through standard scholarship" | for the lead | Ruled for the project lead in round 1; listed under "Left for the project lead" in the notes. Not re-raised. |
| Ruling | basilica, penance, tome, vision | archivist wording in unchanged `modern_contrast` fields; part 16 on basilica | for the lead | Ruled for the project lead; left unchanged. Not re-raised. |
| Dates | all eight | "Dates to restore: None" | n/a | `git diff 09aa8fc1 1c1f8d56` on all eight records: every year and span in a spoken or front-matter field stands as at base. The only years that drop out ("330", "451") were in the old note bodies, which the pass emptied; the same years stand in `sources`, `telling`, `use_note.means` and `years`. |

Items from other round 1 parts, checked:

| Part | Record | Item | Holds? |
|---|---|---|---|
| 16 | emperor-builds-another-basilica | `modern_contrast` "this world's record" | Left for the lead (round 1 part 8 ruled it so). |
| 9 | vigil-in-basilica | three tellers of the vigil | yes. `absent_detail`: "through Augustine's memory, Ambrose's own interested telling and Paulinus's Life of Ambrose". Paulinus 13, lines 3610-3622, tells the soldiers at the doors and the antiphons. |
| 6 | vision-and-alliance | "within a year toleration was law"; no "hunting" | yes. Unchanged; agrees with `ijc.force.constantine-alliance` as part 6 found. |
| 4 | eutropius-at-the-altar | named as John's case of a bishop standing | No change asked; none made. |

## The one change round 1 did not ask for

`ijc.story.vigil-in-basilica`, `absent_detail`: "How close the soldiers actually came to storming the building cannot be known from anything we have." became "We cannot tell how close the soldiers actually came to storming the building." This applies the world's archivist-wording ruling ("anything we have"). The limit is the same and still true. Ambrose Ep. XX.11-13, npnf210 lines 41560-41586, has the basilica "surrounded by soldiers" and soldiers who "had come for prayer not for fighting". Paulinus 13, lines 3611-3618, has the army "sent to guard the doors of the church", then the soldiers "turning their shields" to guard them. Neither text says how near they came to taking it by force. The new wording is in the voice's own words ("We cannot tell"). It is not a telling. No finding.

## Findings

None.

## Checks with no finding

- Scope (rules a to c), all eight records. Every `sources` locus lies inside its source record's `work` line. Ambrose epistles: Ep. XX-XXI and LI are listed. Theodoret: History V.17. Sozomen: III.8, VII.4, VII.25 and VIII.7, whole History. Socrates: VI.5, whole History. Chrysostom: the two homilies on Eutropius. Athanasius: Apol. c. Ar. 21-35, the Julius letter. Confessions: IX.7 only, with no Book 8 cited. Leo: Ep. XXVIII and CIV-CVI. Chalcedon acts: Session II extract and Canon XXVIII, not Percival's general preface. Optatus: Appendices III, X and XII. Vita Constantini: I.28-32. Lactantius: ch. XLIV and XLVIII. No new positive sentence rests on an out-of-scope passage. No in-scope entry was taken out by mistake.
- `sources` form. No duplicate entry for one source in one record. Every entry has `source_id` and `locus`. Every license is `public-domain`. No new entry for `ijc.source.auxentius-letter-ulfila`.
- Recorded tellings. The only `telling` change in the round is the one word that R1-2 required.
- New sentences. The four changed sentences use no "modern", no modern scholar's name, no year after 452 and no archivist wording. They add no ranking, universal, causal link or staged scheme, and no quoted span of 3 or more words. No new quoted span of 8 or more words.
- Shared shapes in this set. Julius answers the Eastern letter ("he wrote back"; "the one he was answering"). The Tome "defined" who Christ is, and no line says "the one Tome". The vigil has three tellers and the people "kept guard". The penance is told by Sozomen and Theodoret with no "only", which leaves room for Paulinus and Augustine. The Homoian demo does not say "one piece of Homoian self-testimony". No line says Ambrose alone stood against an emperor. No spoken line calls our years a window or a boundary.
- Self-consistency. Each changed record was read whole. `text`, `telling`, `absent_detail`, `use_note` and `modern_contrast` agree within each record after the fixes.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` and `git diff 09aa8fc1 1c1f8d56` for all eight records. Each changed record read whole at `1c1f8d56`. Front matter and spoken fields of the four unchanged records reread for the shared shapes.
- The "Round 1 review fixes" section of all eight notes files. Grep of all round 1 review parts for each of the eight ids (hits in parts 4, 6, 9 and 16).
- `work:` and "ONLY"/"only" lines of the thirteen source records cited in the set.
- Sozomen III.8 (npnf202 lines 31262-31276), VIII.7 (43135-43139). Socrates VI.5 (17358-17363).
- Ambrose Ep. LI.6 (npnf210 lines 44076-44080). Ep. XX.11-13 (41556-41590).
- Paulinus, Life of Ambrose 13 (lines 3610-3625) and 24 (4355-4375).
- Augustine, City of God V.26 (npnf102 lines 11136-11222); grep for "Theodosius", "Thessalonic", "penitence".
- Not checked: whether the recorded audio matches the new `telling` of `ijc.story.eutropius-at-the-altar` (outside the repo text).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
