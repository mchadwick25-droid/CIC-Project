# ijc full-read fix pass: independent review, round 1, part 4

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`. Set: 8 changed records (six gravities, two forces). The unchanged list for this part is empty.

VERDICT: REVISE. 2 blocking findings, 4 non-blocking findings, 0 dates to restore.

## Records

| Record | Sentences changed | Result |
|---|---|---|
| ijc.gravity.church-state-alliance | 1 (description) + 1 new sources entry | Pass |
| ijc.gravity.episcopal-independence | 6 (description 2, manifestations 3, not_for 1) + 1 new sources entry | Revise (finding 2) |
| ijc.gravity.orthodoxy-enforcement | 2 (description, means) + locus lines | Pass |
| ijc.gravity.precision-seeking | 1 (description) + 1 new sources entry | Revise (finding 1) |
| ijc.gravity.primacy-claiming | 4 (description 3, manifestations 1) + sources swap | Pass with non-blocking (finding 4) |
| ijc.gravity.sacramental-institutional-tension | 2 (description, manifestations) + sources swap | Pass with non-blocking (finding 5) |
| ijc.force.authority-contest | 1 (manifestations) + locus lines | Pass |
| ijc.force.chalcedon-failed-consensus | 3 (description 1, manifestations 2) + locus | Pass with non-blocking (finding 3) |

Front matter in all eight: no confidence mark was raised. Each gravity's `use_note.status` went from reviewed to provisional. The two force records carry no `use_note` at base or now. Every body is now empty. Each `use_note.means` is one sentence. No `not_for` list is over four lines. Every new sources entry has `source_id`, `locus` and the license `public-domain`, which every other ijc entry for that source carries (theodoret-he 9, sozomen-he 16, ambrose-sermo-contra-auxentium 8, canons-constantinople-381 8). No entry for `ijc.source.auxentius-letter-ulfila` was added. No telling is in this set. No AD year or span was removed or changed.

## Findings

### 1. BLOCKING. ijc.gravity.precision-seeking, `sources`, new entry for ijc.source.canons-constantinople-381

Words: `locus: the Creed of the 150 Fathers (the Spirit worshipped and glorified with the Father and the Son; cic/texts/npnf214_seven-ecumenical-councils.xml, lines 13436-13439)`.

The cited lines are not the Creed of the 150 Fathers. In npnf214 the Creed of the 150 Fathers starts under the heading at line 13342 ("The Holy Creed Which the 150 Holy Fathers Set Forth"). Its Spirit clause is at lines 13393-13396: "And [we believe] in the Holy Ghost, the Lord and Giver-of-Life, who proceedeth from the Father, who with the Father and the Son together is worshipped and glorified, who spake by the prophets." Lines 13436-13439 belong to the editor's Notes, under "The Creed Found in Epiphanius's Ancoratus (Cap. cxx.)" at line 13417. The editor dates that creed to 374, "seven years before this Second Ecumenical Council" (endnote at lines 13452-13453). The same wrong lines appear in the notes file ("Creed of 381 (npnf214 lines 13436-13439 ...)"). The sentence it supports, "Constantinople affirmed the full divinity of the Spirit", stands. Only the locus is wrong.

Fix: change the line numbers in the locus to "lines 13393-13396".

### 2. BLOCKING. ijc.gravity.episcopal-independence, `description` and `use_note.means` (left as they were; the fixer raised them under Not settled)

Words: description "As we tell it, this ground belongs to one bishop's career." `use_note.means` "...we tell of it only in Ambrose's career."

The ground the record names is "sacramental and moral leverage", not a see's rank. Vendored texts with source records in this world tell other bishops refusing a ruler on that ground in our years:
- Theodoret, Ecclesiastical History II.13, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, line 9663 (chapter heading "Conference between Liberius, Pope of Rome, and the Emperor Constantius"), lines 9678-9683 ("O Emperor, ecclesiastical sentences ought to be enacted with strictest justice ... it is not possible for us to condemn a man unheard and untried") and line 9749 ("My standing alone does not make the truth a whit the weaker").
- Sozomen VIII.20, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 43917-43925 ("He did not yield, but added fuel to her indignation by still more openly declaiming against her in the church"). The fixer cites this same passage in the notes to justify narrowing the other limit.

The record's own relations also name `ijc.story.eutropius-at-the-altar` and `ijc.quote.eutropius-right-of-refuge` as illustrations of this gravity, both in John's career, not Ambrose's. So "only in Ambrose's career" is a false limit, and the record contradicts itself. The fixer's narrowed sentence ("No later bishop in our years brings an emperor to penance") is true; I searched npnf202, npnf203, npnf212 and npnf214 for "penance" and "excommunicat" with an emperor. The only case after Ambrose is a monk, not a bishop (npnf203 line 17907).

Fix (description): "As we tell it, only one bishop keeps an emperor from the offering. Others, like Liberius and John, also refused a ruler." Fix (means): "A bishop's authority to refuse an emperor rests on sacramental and moral leverage, not his see's rank; we tell of an emperor kept from the offering only in Ambrose's career." If the record keeps "Others, like Liberius ...", add a sources entry for ijc.source.theodoret-he, locus "II.13 (Liberius before Constantius; npnf203 lines 9663-9749)", license public-domain, and give the existing Sozomen entry the VIII.20 lines too.

### 3. NON-BLOCKING. ijc.force.chalcedon-failed-consensus, `confidence.divergence_note` (not changed, now contradicted by the change)

Words: "the rejection itself (Egypt's resistance at the council ...) is NOT witnessed in this edition's own extracts - the Egyptian bishops' protest scene is in the complete acts, which this build's vendored base does not carry".

After this pass the manifestation and the chalcedon-acts locus cite the scene in the vendored edition: npnf214 lines 22504-22505 ("From the Fourth Session of the same Holy Synod, having reference to the matter of the Egyptian Bishops") and lines 22513-22521 ("the most religious bishops of Egypt have postponed for the present their subscription to the letter of the most holy Archbishop Leo ... until the ordination of the new bishop of the metropolis of Alexandria"). The note is now false on its face, and the record contradicts itself. It is not a spoken field, so this is non-blocking. The fixer did not touch the confidence block, which is right; the wording and `verification_state` go to the project lead.

Minimal true wording for the note's first clause: "The Egyptian bishops' delay in signing Leo's letter at the fourth session is in this edition's extracts (printed as Canon XXX). The later hardening into lasting division is not, and rests on the standard scholarship."

### 4. NON-BLOCKING. ijc.gravity.primacy-claiming, `description`

Words: NEW "Leo stated it in his letters." OLD "Leo stated it fully in the Tome and in a letter."

The change is right. The Tome argues Christ's two natures; Ep. CIV.3 (npnf212 lines 9076-9095, "though he cannot make it an Apostolic See") states the claim. But Leo also states Rome's standing in his sermons, which this world licenses: `ijc.source.leo-sermons`, work "Sermon 3 (on the anniversary of his elevation: Peter speaking in his successors) and Sermon 82". Saying "in his letters" alone is thinner than the licensed texts allow. Nothing is wrong. Could be stronger: "Leo stated it in his letters and his sermons", with a leo-sermons entry (locus Sermon III; license public-domain).

### 5. NON-BLOCKING. ijc.gravity.sacramental-institutional-tension, `description`

Words: "Damasus holds both at once. He claims the honor of the church where the apostle sat. He also calls himself unworthy of that honor."

The two later sentences stand on Theodoret V.10, npnf203 lines 16081-16090 ("Inasmuch as your love renders to the apostolic see the reverence which is its due"; "even though in the holy church in which the holy apostle sat ... we nevertheless confess ourselves to be unworthy of the honour"). The letter is in the Theodoret source record's scope ("the synodical letter against Apollinarius"). The frame sentence "holds both at once" adds a reading: the letter shows the see's honor and Damasus's own lack of worth, not two grounds of authority he holds together. It is a fair gloss, not a fault. Could be stronger: drop "Damasus holds both at once." and open with "Damasus speaks of the honor of the church where the apostle sat." The `use_note.means` word "managed" came from the removed Damasus sentence ("Damasus MANAGES the tension"); it still reads true of the whole record, so no change is needed.

### 6. NON-BLOCKING. ijc.force.chalcedon-failed-consensus, `description` against its new manifestation

Words: description "They reject it at once, beginning in Egypt at the council itself. ... The refusal at the council itself shows this was no longer so." New manifestation: "the Egyptian bishops at the council itself put off signing Leo's letter until their own archbishop was ordained".

The passage (npnf214 lines 22513-22516) says they postponed "not because they oppose the Catholic Faith". The description keeps "reject" and "refusal" under the world's ruling (entry 43-45, "Egypt rejected the definition at once"), so the fixer is not at fault. But the record now tells the same scene two ways, and the scene is about Leo's letter at Session IV, before the Definition. Passed to the project lead below.

## Dates to restore

None. No AD year or span was removed or changed in this set. Years kept: 386, 388, 390 (episcopal-independence); 341, 381, 451 (primacy-claiming); 359, 360, 380 (orthodoxy-enforcement); "Julius (341)" and "three weeks later" (authority-contest); every `use_note.years` range.

## Rulings on the fixers' unsettled items

- church-state-alliance, `use_note.years` 312-451: policy (dates). For the project lead.
- episcopal-independence, "this ground belongs to one bishop's career" and "we tell of it only in Ambrose's career": CONTRADICTED. Theodoret II.13 (npnf203 lines 9663-9749, Liberius) and Sozomen VIII.20 (npnf202 lines 43917-43925, John). Rewording in finding 2.
- episcopal-independence, 386, 388, 390 and years 386-390: policy (dates). For the project lead.
- orthodoxy-enforcement, 359, 360, 380 and years 312-451: policy (dates).
- orthodoxy-enforcement, `divergence_note` names Hanson: unspoken field. Not a gate failure. For the project lead.
- precision-seeking, years 325-451: policy (dates).
- primacy-claiming, 341, 381, 451 and years 341-451: policy (dates).
- primacy-claiming, ijc.term.primatus and ijc.figure.damasus still voice the epigram program: see "same fault elsewhere".
- sacramental-institutional-tension, years 312-451: policy (dates).
- authority-contest, "Julius (341)" and "three weeks later": policy (dates). The span fits the acts: Session II receives the Tome (npnf214 lines 19996-20002) and Canon 28 comes later at the same council.
- authority-contest, `description` readability (FK 15.9): not changed in this pass. For the project lead.
- chalcedon-failed-consensus, `divergence_note` and `verification_state`: the note is CONTRADICTED by npnf214 lines 22504-22521 (finding 3). The confidence marks are the project lead's call.

## Second read of unchanged records

The unchanged list for part 4 is empty, so there were no unchanged records to read.

## For the project lead

- Chalcedon and Egypt (finding 6): the world ruling says "Egypt rejected the definition at once". The vendored Session IV text says the Egyptian bishops postponed signing Leo's letter, "not because they oppose the Catholic Faith" (npnf214 lines 22513-22516). `ijc.force.chalcedon-failed-consensus` now tells it both ways. Should "reject" and "refusal" stay?
- `ijc.force.chalcedon-failed-consensus` `divergence_note` and `verification_state: verified-via-authority`, `citation_specificity: B`: the scene is in the vendored edition (finding 3).
- Possible widening of the source record (not used here): none needed for this set. No new entry in this set rests on a passage outside its source record's scope. Episcopal-independence's Confessions entry stays at IX.7, which the record licenses. Theodoret V.10 is inside "embedded Damasus documents". The 381 creed is inside "the associated creed tradition". Ambrose's Sermon 36 and Sozomen VII.25 are inside their works.
- "Chalcedon's settlement" stands in orthodoxy-enforcement (manifestations) and chalcedon-failed-consensus (description). It names the council's whole outcome, not the Tome, so I did not count it against the "defined, not settled" ruling. Say if you want it changed.

## For the build thread: same fault elsewhere

- `ijc.figure.damasus`, `dates.floruit`: "the martyr-epigram program" (line 38). Same unsupported claim the fixers removed here; only Jerome's notice of verses is vendored (De Viris 103).
- `ijc.quote.socrates-damasus-election`, body: "the one that built the martyr-verse program" (line 57). Body, not spoken.
- Noticed outside my set: `ijc.core.imperial-juridical`, a sources entry changed in this pass now reads `locus: Confessions IX.6-7 (his baptism and tears at the hymns ...)`. IX.6 is outside the Confessions source record's license ("Book 9 ch. 7 and Book 8 ONLY"). The part that reviews that record should test it.

## What was searched

- For each record: `git diff 09aa8fc1 2b2fa4e6`, the record whole in the working tree, and its notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- Passages opened and read: npnf210 lines 42650-42668 (Sermon against Auxentius 35-36) and 44155-44192 (Ep. LI); npnf202 lines 9560-9576 (Socrates II.41), 40605-40626 (Sozomen VII.4), 42180-42200 (Sozomen VII.25), 43910-43928 (Sozomen VIII.20); npnf203 lines 9663-9760 (Theodoret II.13), 16066-16096 (Theodoret V.10); npnf212 lines 9076-9096 (Leo Ep. CIV.3); npnf214 lines 13342-13460 (the 381 creed and the editor's notes), 19980-20003 (Session II), 22495-22545 (Session IV on the Egyptian bishops); npnf109 lines 17800-17815 and 17920-17955 (Chrysostom on Eutropius).
- Limit tests: "penance" and "excommunicat" in npnf202, npnf203, npnf212, npnf214, to test "No later bishop in our years brings an emperor to penance" (holds) and to look for bishops refusing a ruler (Liberius, John found).
- Scope: every ijc source record's `work:` line, to test each new sources entry against its stated scope.
- License lines: counted every license value on ijc entries for theodoret-he, sozomen-he, leo-letters, chalcedon-acts, ambrose-sermo-contra-auxentium and canons-constantinople-381.
- Record-talk and gate words in the eight records ("survive", "our record", "evidence", "attested", "documented", "preserved", "record(s)", "modern", "scholar", "source"): none in a spoken field. "Documented", "modern" and "Hanson" appear only in confidence blocks.
- Epigram claims across `records/ijc` ("epigra", "in stone", "martyr-verse", "martyr shrines").

What I could not check: nothing in this set was out of reach.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
