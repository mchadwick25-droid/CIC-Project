# ijc full-read fix pass: independent review, round 1, part 2

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`. Set: 8 changed records, 0 unchanged records.

VERDICT: REVISE (2 blocking, 6 non-blocking; 0 dates to restore)

## Records reviewed

| Record | Sentences or items changed | Result |
|---|---|---|
| ijc.dw.received-not-seen | 3 (text 1, tensions 2), plus one locus | Pass |
| ijc.dw.record-under-question | 9 (text 4 with one cut, positions 3, tensions 1, not_for 1), plus 4 new source entries | Revise (finding 2) |
| ijc.dw.room-for-hesitation | 5 (text 3, tensions 1, not_for 1), plus 1 new source entry | Revise (finding 1) |
| ijc.dw.women-authority-cost | 9 (text 6, tensions 2, means 1), plus 1 new source entry | Pass with non-blocking (finding 3) |
| ijc.term.basilica | 2 (informational, evidential) | Pass with non-blocking (findings 5, 7) |
| ijc.term.communio | 3 (informational, evidential, personal) | Pass |
| ijc.term.concilium | 3 (plain_meaning, informational, evidential), plus 2 new source entries | Pass with non-blocking (finding 4) |
| ijc.term.haeresis | 5 sentences in 4 fields, plus 1 new source entry | Pass with non-blocking (finding 6) |

Front matter in all eight: no confidence block changed (checked against `09aa8fc1`); `use_note.status` is provisional; body is empty; `use_note.means` is one sentence; `not_for` has at most four lines; no duplicate `sources` entry; every entry has `source_id` and `locus`; every new license value is `public-domain`, the value all other ijc entries for that source carry. No new `sources` entry for `ijc.source.auxentius-letter-ulfila`. No new quoted span of 8 or more words. No telling in this set.

## Findings

### 1. BLOCKING. ijc.dw.room-for-hesitation, `sources`: new entry outside the source record's scope

New entry: `source_id: ijc.source.augustine-confessions`, locus "VI.4.6 (npnf101 lines 9077-9078) and VII.19.25 (npnf101 lines 11390-11392), Augustine's own early doubt in his own words".

The lines exist and say it. `cic/texts/npnf101_augustine-confessions-letters.xml` line 9077: "all this time I restrained my heart from assenting to anything,"; line 11390-11391: "But I thought differently, thinking only of my Lord Christ as of a man of excellent wisdom". But `records/ijc/source/ijc.source.augustine-confessions.md` line 17 reads "Confessions, Book 9 ch. 7 and Book 8 ONLY", and its body says "The license does not extend to the rest of the Confessions." Book VI and Book VII lie outside that scope.

The text change it backs is right under rule (a). Old: "A private believer's quiet doubt is something none of us wrote down. Our doubters are bishops with pens." New: "A private believer's quiet doubt we seldom hear. The doubters we hear are mostly bishops with pens." The old line was a false limit (Augustine wrote his doubt down), and the new limit is true. The same holds for tensions[1] and not_for[0]. Only the new entry is at fault.

Fix: remove the new `augustine-confessions` entry. Keep the softened text, tensions[1] and not_for[0]. List Confessions VI.4.6 and VII.19.25 for the project lead as a possible widening of the source record. Book 8 offers no substitute here: it tells a struggle of the will after Augustine says he is "now certain," not a doubt of belief.

### 2. BLOCKING. ijc.dw.record-under-question, `positions[2]`: archivist's wording in a changed spoken line

New words: "what was kept leans toward the side that kept it - the shape of what we hold is itself a sign of who held power".

"what we hold" speaks of the community's evidence as a store of documents. The project lead's ruling of 2026-12-16 (WORLD_ijc.md) forbids this, and the brief names "what we kept" and "among the letters we hold" as examples. The fixer brought "we hold" into this line in this pass. The old line said "what was kept". The fixer also removed this kind of wording from tensions[0] of the same record, so the record now breaks its own fix.

Fix: "what was kept leans toward the side that kept it. The shape of what we tell is itself a sign of who held power."

### 3. NON-BLOCKING. ijc.dw.women-authority-cost, `tensions[0]`: Ambrose dropped as a teller of Justina

New words: "For Justina it is Augustine and later tellers."

The fixer's notes call the old "Ambrose against Justina" contradicted, because Ambrose's letter does not name her. Ambrose's own letter does write against a woman behind the attack, though without naming her. `cic/texts/npnf210_ambrose-select-works-letters.xml`, Ep. XX.17, lines 41641-41643: "we know that those temptations are more severe which arise through women"; Ep. XX.18, lines 41663-41672: "Why should I relate that Jezebel ... also persecuted Elisha ... or that Herodias caused John the Baptist to be slain? ... Of women change follows on change, their hatreds alternate". The old line was not contradicted in substance. The new line leaves out the hostile writer closest to the events. It is not false, since Ambrose does not name her. The record's text and not_for stay true.

Fix: "For Justina it is Ambrose, who blames a woman without naming her, then Augustine and later tellers." Ambrose Ep. XX is already cited by `ijc.source.ambrose-epistles` in this record.

### 4. NON-BLOCKING. ijc.term.concilium, `senses.informational`: a traditional number told as a headcount

New words: "There were 318 fathers at Nicaea and 150 at Constantinople."

Chalcedon Session IV gives these numbers (`cic/texts/npnf214_seven-ecumenical-councils.xml` lines 20127-20129: "the exposition of the 318 fathers assembled at Nice and with the decrees of the 150 fathers afterwards assembled in the royal city"). But the same record now cites Eusebius's Life of Constantine, and Eusebius gives his own count as an eyewitness: III.8, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` line 64361: "bishops exceeded two hundred and fifty". Socrates says "more than three hundred" (npnf202 line 3307). The sources do not strictly contradict 318. Still, the voice states one number as a count where its own witnesses differ.

Fix: "We spoke of the 318 fathers at Nicaea and the 150 at Constantinople."

### 5. NON-BLOCKING. ijc.term.basilica, `senses.evidential` and the eusebius-vita-constantini locus: "long porticos" lies outside the locus

New words: "It had marble floors, a gilded roof, and long porticos on great columns." Locus: "III.36-37 (npnf201 lines 65103-65145)".

Marble floors (line 65112), the gold-covered roof (line 65122) and "columns of great size" (line 65137) are in the locus. "porticos of great length" is III.35, line 65100, outside the locus. In Eusebius those porticos surround the open court. The pillared porticos stand along the church. Joining them is a fair summary of the building, but the locus does not cover it.

Fix: change the locus to "III.35-37 (npnf201 lines 65097-65145)".

### 6. NON-BLOCKING. ijc.term.haeresis, `sozomen-he` locus for "found their see declared empty"

New locus clause: "VII.7 (npnf202 lines 40775-40778), a bishop to be elected to the vacant see of Constantinople". VII.7 (line 40776-40777: "electing a bishop to the vacant see of Constantinople") tells of a council filling a vacancy. The act that emptied the see under the law is in VII.5: `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 40668-40670: "The emperor sent to command Demophilus to conform to the ... sentiments, or else to vacate the churches". The sentence is supported, but the locus points to the weaker passage.

Fix: change the clause to "VII.5 (npnf202 lines 40668-40683), Demophilus told to conform or give up the churches".

### 7. NON-BLOCKING. ijc.term.basilica, held claim: the search missed one passage

The held words were "Rome's great basilica over Peter's shrine among the first". The notes say no text with an ijc source record tells of a church of Peter at Rome, apart from the Vatican trophies. Sozomen IX.10 does: npnf202 lines 45087-45090: "he conducted her to the church of Peter the apostle, and gave six pieces of gold for her support to the officers who were guarding the church". It is still true that no text says the church stood over the shrine, was great, or was "among the first", so the cut was warranted. If a Roman example is wanted, a true short form is "such as the church of Peter the apostle at Rome" (Sozomen IX.10). The informational sense reads correctly without it.

### 8. NON-BLOCKING (notes only). ijc.dw.record-under-question notes: Homoian documents

The notes say: "the only Homoian document of their own (Auxentius's letter) is unvendored." Socrates gives the Homoian creeds in full. II.37 (npnf202 line 8557: "like to the Father who begat him, according to the Scriptures") and II.41 (line 9485: "the Acacians assemble at Constantinople, and confirm the Creed of Ariminum"; creed at line 9542). The spoken sentence "we know mostly from its enemies' histories" is still true, because those creeds come to us through Socrates. Fix the notes' line only.

## Dates to restore

None. The diff shows no AD year or span removed or changed in this set. Kept as they were: "Milan in 386" (basilica), "Nicaea (325), Constantinople (381), Ephesus (431), Chalcedon (451)" (concilium), "from 325" (haeresis), "nearly three hundred years after Jesus" (received-not-seen), "For decades afterward" (room-for-hesitation), `years.from: 386` (women-authority-cost).

## Rulings on the fixers' unsettled items

- received-not-seen, "Nicaea met nearly three hundred years after Jesus": a dating question for the project lead. No vendored text contradicts it. Left as it is.
- record-under-question, the `theodoret-he` entry (II.17; V.10-11) after the Damasus sentence was cut: not a spoken sentence. The entry still supports "letters between named men about named disputes", because Theodoret gives Damasus's synodical letters whole (npnf203 lines 10196, 16066, 16132, cited in the notes). Keep it.
- room-for-hesitation, "For decades afterward" span: a dating question for the project lead.
- room-for-hesitation, Hilary locus "De Synodis" not exact for "For decades afterward, serious men confessed differently about the Son and argued their case from scripture": supported. Socrates II.37 and II.41 set out the creeds that differ from Nicaea (npnf202 lines 8557, 9409-9415, 9542), and Hilary's De Synodis gives the Sirmium creed in full (npnf209 line 1743, editor's introduction says he "cites at full length"). A line-exact Hilary locus would be stronger. Non-blocking.
- women-authority-cost, `years.from: 386` against the editor's 385: a dating question for the project lead.
- women-authority-cost, `divergence_note` still calls "the same volume's own chronology" a warrant for naming Justina: not a spoken field. For the project lead. The note would be truer if it named Sozomen VII.13 and Socrates V.11, which also name her (npnf202 lines 41170-41172 and 15408-15412).
- basilica, "Milan in 386": a dating question for the project lead.
- basilica, `canon_cells` F5-E and retrieve_when "what archaeology would show": a policy question for the project lead.
- basilica, `senses.translational` contrasting the ancient word with the pope's honor today: by the brief, "modern" in translational is the project lead's open question, not a finding.
- basilica, De Virginibus in npnf210 with no ijc source record: for the project lead.
- concilium, the years 325, 381, 431, 451: a dating question for the project lead.
- haeresis, "from 325": a dating question for the project lead. The creed's anathemas stand in the Nicene text (npnf214 lines 2418-2429). The year itself rests on the standard dating.

## Second read of unchanged records

The unchanged list for this part is empty, so no records were read for this section.

## Consistency

- Constantine "stopped hunting the church": no record in this set says it (grep of all `records/ijc` and `records/worlds/ijc.yaml`: no match).
- Tome "defined": concilium now reads "The same council that defined who Christ is", which matches Open Gaps entries 43-45.
- Damasus: record-under-question cut the doubt over Damasus's documents, which matches the world's decision. No record in this set voices it.
- Women's own words: women-authority-cost now says "we cannot give you her own words" of Pulcheria. That matches Leo's collection, where Ep. LXXVII "From Pulcheria Augusta to Leo" is printed only as an editor's summary (npnf212 lines 7908-7919).
- Constantine's vision and dream: record-under-question tells Lactantius's dream (anf07 line 10620) and Eusebius's report of "a cross of light in the heavens" then a dream (npnf201 lines 61204-61207, 61272-61276) without blending them. The army's sight is not voiced, so Open Gaps entry 41 is kept.
- Justina: women-authority-cost and record-under-question both use Sozomen VII.13 (npnf202 lines 41170-41200). They do not conflict.
- Archivist's wording: see finding 2, where the record breaks the fix it made in its own tensions[0].

## For the project lead

- Possible widening of `ijc.source.augustine-confessions` to Book VI.4.6 and VII.19.25 (Augustine's own doubt before his baptism), from finding 1.
- Sozomen IX.10 (npnf202 lines 45087-45090), "the church of Peter the apostle" at Rome, if the basilica term should keep a Roman example (finding 7).
- Ambrose, De Virginibus III.1 (npnf210 line 38137), "the Church of St. Peter" at Rome: possible new source record.
- The dating items listed under Rulings.
- women-authority-cost `divergence_note` wording (see Rulings).

## For the build thread: same fault elsewhere

The notes for this set name no other record with the same fault. Outside this set, the diff adds `augustine-confessions` loci outside "Book 9 ch. 7 and Book 8" in: `ijc.dw.baptism-threshold` (Confessions I.11.18; IX.6.14), `ijc.dw.marriage-ranked` (IX.9.19), `ijc.demo.ordinary-day` (IX.9, IX.11), `ijc.demo.reading-confusion` (IX.6) and `ijc.core.imperial-juridical` (IX.6-7). Book 8 loci were added in `ijc.limit.jesus-to-you`, `ijc.limit.reading-alone` and `ijc.limit.f5-ordinary-day`. These are allowed only where they ground a corrected limit. I did not read those records. Their reviewers should test them under rule (b).

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for each of the eight records. Each record read whole in the working tree. The YAML was compared with the base by script for confidence, status, body, `not_for`, `means`, duplicate and incomplete source entries.
- Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- Source records' `work` and body for scope: augustine-confessions, sozomen-he, lactantius-de-mortibus, eusebius-vita-constantini, leo-letters, chalcedon-acts, ambrose-epistles, socrates-he, theodoret-he. Only augustine-confessions carries an ONLY scope among those cited by new entries in this set.
- License values for those sources across every ijc record (all `public-domain`).
- Every cited line range was opened in `cic/texts/`: npnf101 (9077-9078, 11390-11392, 13743-13772), anf07 (10616-10620), npnf201 (61193-61212, 61264-61282, 64279-64291, 64361, 65085-65150, 66060-66147), npnf202 (2959-2980, 3307, 8420-8465, 9485-9542, 15404-15413, 40610-40628, 40630-40683, 40765-40780, 41165-41202, 45078-45092), npnf210 (41450-41464, 41620-41680, 44183), npnf212 (7905-7920, 8045-8086, 9255-9262), npnf214 (20095-20130, 20242-20253, 22576-22595).
- Ambrose npnf210 Ep. XX for "Justina", "Jezebel", "Herodias", "woman", "empress".
- All vendored files named by ijc source records for "Vatican", "church of Peter", "church of St. Peter".
- npnf201 for the Nicaea bishop count. npnf202 for "three hundred" and the Homoian "like to the Father" creeds. npnf209 for "Sirmium".
- All `records/ijc` and `records/worlds/ijc.yaml` for the old faulty phrases ("hardly know at all", "none of us wrote down", "left us her own voice", "settled Christ", "chief tool", "from Theodosius onward", "live scholarly question", "over Peter's shrine", "stopped hunting", "operative mechanism", "what we hold").
- The changed records' spoken fields for record-talk words ("record", "source", "survives", "reach us", "evidence", "attested", "documented", "preserved", "modern", "scholar").

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
