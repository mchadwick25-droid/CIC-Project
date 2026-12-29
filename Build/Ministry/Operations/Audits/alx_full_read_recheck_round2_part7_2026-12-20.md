# alx full-read fix pass: review round 2, part 7 (term records), targeted recheck

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 state `ef6f6dd8`. Base `6a47f10f`. Set: alx.term.allegoria, anastasis, arete, christ, eikon, eucharistia, fall-descent, homoousios, interpretation, logos, theosis, transformation. Round 1 review: `alx_full_read_review_round1_part7_2026-12-20.md`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 0 dates to restore, 0 dates missing)

## Table of round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) | alx.term.eikon, senses.informational | yes | De Inc 3.3, npnf204 lines 16169-16175; 11.3, lines 16581-16586 |
| F2 | alx.term.christ, informational sentence 4; evidential (optional) | yes, both | Eusebius HE I.3.8, npnf201 lines 7489-7494; Comm. John I.30, anf09 lines 21727-21737 |
| F3 | alx.term.eucharistia, informational sentence 3; locus | yes | Stromateis I.1, anf02 lines 27350-27358 |
| F4 | alx.term.fall-descent, evidential sentence 1 | yes | Rufinus prologue, anf04 lines 22318-22329 |
| F5 | alx.term.logos, informational; locus | yes, reworded | Comm. John I.23, anf09 lines 21319-21330, 21460-21476 |
| F6 | alx.term.theosis, evidential sentence 3; locus | yes (see finding 1 on self-consistency) | Comm. John II.2-3, anf09 lines 22540-22568 |
| F7 | alx.term.transformation, informational sentence 3 | yes ("So" dropped) | Stromateis VII.7, as round 1 |
| F8 / ruling | alx.term.anastasis, De Inc 44.4-6 locus | yes (44.4-6 and 31.4 added) | npnf204 lines 18270-18292, 17575-17577 |
| F8 / ruling | alx.term.arete, Vita Antonii "(whole)" | yes (VA 14) | npnf204 lines 31601-31616 |
| F8 / ruling | alx.term.fall-descent, De Inc 4-6 locus | yes (4.4-6 and 8.4 added) | npnf204 lines 16217-16237, 16436-16441 |
| F8 / ruling | alx.term.homoousios, Contra Arianos II.70 locus | yes | npnf204 lines 49711-49730 |
| Cross-set | alx.term.homoousios, informational "the highest creature" | yes | Contra Arianos II.19, npnf204 lines 46728-46733 |
| Dates | none listed | n/a | round 1 "Dates to restore: None" |

Not re-raised (left for the lead by rule): logos "at Nicaea in 325"; homoousios "(325)" and "writing decades later"; all `use_note.years`; Rufinus as a teller after the window.

## Checks on each fix

- eikon (F1). New text: "So reason and the power to know God belong to the image itself. Athanasius calls that image a further gift. God did not merely create us, as he did the beasts. He gave us a share in the power of his Word, so that we are rational." De Inc 3.3: "He gave them a further gift, and He did not barely create man, as He did all the irrational creatures on the earth, but made them after His own image, giving them a portion even of the power of His own Word; so that having as it were a kind of reflexion of the Word, and being made rational" (lines 16170-16175). The contradicted "not extras added onto human nature" is gone. "merely" for "barely" is a fair rendering. The new locus "3.3 ... lines 16169-16175" is exact. Fixed.
- christ (F2). "Eusebius, a later teller, calls him the only high priest, the only King, and the chief prophet of the Father" matches HE I.3.8, "the only high priest of all, and the only King of every creature, and the Father's only supreme prophet of prophets" (npnf201 lines 7492-7494). Evidential now reads "the Logos made man, Christ in his human soul and King by the divine in him", which matches Comm. John I.30, "it is as a man that He is Christ, in respect of His soul ... but that He is conceived as king in respect of the divine in Him" (anf09 lines 21735-21737). The two fields now agree.
- eucharistia (F3). "of letting each one take his own part, as his conscience judges" stands on "custom enjoin that each one of the people individually should take his part. One's own conscience is best for choosing accurately or shunning" (anf02 lines 27355-27357). Locus widened to 27350-27358 and covers both lines. Fixed.
- fall-descent (F4). "Origen's De Principiis, in the Latin of Rufinus, carries the account" no longer pre-answers sentence 4. Record reads consistently with quick_meaning and translational. New De Inc locus: "transgression of the commandment was turning them back to their natural state ... corruption into nothing" (lines 16227-16229) and 8.4 "whereas men had turned toward corruption, He might turn them again toward incorruption, and quicken them from death" (lines 16438-16441). Note: section 4.4 begins at line 16217, a few lines above the stated 16226; the quoted words do sit inside 16226-16236, so this is not a finding.
- logos (F5). New: "Origen warns that the title Word must be searched out like his other titles. He is not a mere spoken word of the Father, but a being with his own essence." Comm. John I.23: "they imagine the Son of God to be the utterance of the Father deposited, as it were, in syllables ... let them say that God the Word is a separate being and has an essence of His own" (anf09 lines 21468-21474); "as in the case of each of the titles spoken of above ... the same course must be followed when we find Him called the Word" (lines 21474-21477). No quoted span of 3+ words is off. Fixed, and stronger than round 1's wording.
- theosis (F6). New: "Origen says that others become gods by having a share of God, through the Word." Comm. John II.3, "other beings besides the true God, who have become gods by having a share of God" (lines 22566-22568); II.2, "It was by the offices of the first-born that they became gods" (lines 22550-22551). The Son is no longer placed among those made God by sharing. True to the passage. See finding 1.
- transformation (F7). "So" removed; nothing else changed.
- anastasis, arete, homoousios loci (F8). Each new `sources` entry has exactly `source_id`, `locus`, `license`. anastasis now has two De Inc entries with different loci; not a duplicate. Lines checked: 44.5 "it was required that life also should be wound closely to the body, that so the body, by putting on life in its stead, should cast off corruption" (18276-18279); 31.4 "while it died as mortal, it came to life again by reason of the Life in it" (17576-17577); VA 14 "nearly twenty years ... guided by reason, and abiding in a natural state" (31599-31616); Contra Arianos II.70 "man had not been deified if joined to a creature, or unless the Son were very God" (49729-49730).
- homoousios cross-set item. Old: "fully God, not the highest creature." New: "fully God, not a creature. The Arians had called him a creature, but not as one of the creatures." Contra Arianos II.19: "the answers, which they returned to Alexander of blessed memory ... They wrote thus: 'He is a creature, but not as one of the creatures'" (npnf204 lines 46728-46732). The 3+ word span "a creature, but not as one of the creatures" matches exactly. "the Arians" is Athanasius's own name for "they" in this chapter, and the source record `alx.source.athanasius-contra-arianos` exists. The ranking "highest" is gone. The record now reads consistently: quick_meaning "fully God, not made", means "fully God and not a creature", personal "only God can join us to God". Fixed. "Arians" is not a modern name or later year.

## Findings

1. NON-BLOCKING (self-consistency). alx.term.theosis, `senses.evidential` sentence 3 against `use_note.not_for` line 1. Evidential: "Origen says that others become gods by having a share of God, through the Word." not_for: "saying that humans become gods". The sentence is true to Comm. John II.3, "other beings besides the true God, who have become gods by having a share of God" (anf09 lines 22566-22568), and the same tension already stood in Clement's line ("how man may become God", Protrepticus I, anf02 lines 15350-15351). But the new wording is now a flat "become gods", the very words not_for bars, so the voice may hear its own record as conflicting. Origen's point is that such gods are so only by sharing: "is not to be called simply God (with the article), but rather God (without article)" (lines 22544-22545). Minimal fix, either one: (a) evidential: "Origen says that others become gods only by having a share of God, through the Word. They are never God in their own right." or (b) not_for line 1: "saying that humans become gods by nature or in their own right".

## For the build thread: same fault elsewhere

The theosis fixer's note and the homoousios note say "highest creature" also stood in alx.dw.was-jesus-god and alx.term.son-of-god. In alx.term.son-of-god it now appears only at line 52 (a false_friend) and line 69 (a not_for line), both as things to deny; outside this set, not judged here.

## What was searched

- `git diff ef6f6dd8 310dbeba` for all twelve records. allegoria and interpretation were not touched in this round (no round 1 fault). The other ten were read whole in the working tree after the fixes.
- "Round 1 review fixes" sections of the notes files for homoousios and theosis, read in full.
- Passages read at the stated lines: npnf204 (De Inc 3.3, 4.4-6, 8.4, 31.4, 44.4-6; Contra Arianos II.19, II.70; Vita Antonii 14); anf09 (Comm. John I.23 lines 21455-21478, I.30 lines 21725-21738, II.2-3 lines 22540-22570); anf02 (Stromateis I.1 lines 27348-27359); npnf201 (HE I.3.8 lines 7486-7495).
- Source records: `ls records/alx/source` for athanasius-contra-arianos, de-incarnatione, vita-antonii (all present); head of alx.source.athanasius-contra-arianos.
- grep "highest creature" over records/alx.
- Dates: round 1 listed none; the round's diff over these ten records changes no year or span.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
