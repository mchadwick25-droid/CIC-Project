# alx full-read fix pass: review round 1, part 7 (term records)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`. Set: 11 changed term records, 1 unchanged (alx.term.homoousios).

VERDICT: REVISE (1 blocking, 8 non-blocking; 0 dates to restore)

## Table of changed records

| Record | Sentences changed | Result |
|---|---|---|
| alx.term.allegoria | evidential (4 sentences); locus; body removed | Pass |
| alx.term.anastasis | personal (2 sentences); new locus | Pass |
| alx.term.arete | informational (4), evidential (3 new), personal (2), not_for line 1; locus | Pass |
| alx.term.christ | informational (4), personal (2 new); 3 new loci | Pass with non-blocking (finding 2) |
| alx.term.eikon | informational (5); 2 new loci | REVISE (finding 1) |
| alx.term.eucharistia | plain_meaning, informational (3), evidential (2), personal, means; locus | Pass with non-blocking (finding 3) |
| alx.term.fall-descent | evidential (4); locus | Pass with non-blocking (finding 4) |
| alx.term.interpretation | plain_meaning, informational (4), quick_meaning; new locus | Pass |
| alx.term.logos | informational (1 new), evidential (2); locus | Pass with non-blocking (finding 5) |
| alx.term.theosis | informational, evidential (3); 2 new loci | Pass with non-blocking (finding 6) |
| alx.term.transformation | informational (3), evidential (3); loci | Pass with non-blocking (finding 7) |

Front matter, all eleven: no confidence field changed (diff has no confidence lines); `use_note.status` is provisional in each; body after the closing `---` is empty in each; `use_note.means` is one sentence in each; `not_for` has at most three lines in each. No record-talk words in emic spoken fields ("surviving" in anastasis false_friend is of a soul, not a text). No modern scholar's name, the word "modern", or a year after the window in any spoken field.

## Findings

1. BLOCKING. alx.term.eikon, `senses.informational`, sentences 4 and 5: "So reason and the power to know God are not extras added onto human nature. They are what the Logos's image looks like in a creature." The rewrite now puts this right after Athanasius ("Athanasius says God gave us a share in his own Image ... So reason ..."), so the voice draws the conclusion from him. Athanasius says the opposite about being "added": De Incarnatione 3.3, "having perceived its inability, by virtue of the condition of its origin, to continue in one stay, He gave them a further gift, and He did not barely create man, as He did all the irrational creatures on the earth, but made them after His own image, giving them a portion even of the power of His own Word; so that having as it were a kind of reflexion of the Word, and being made rational" (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 16169-16175). Also 11.1, "the things made fell far short of being able to comprehend and know their Maker" (lines 16571-16572), and 11.3 "by such grace" (line 16583). The record's own locus "3-5" covers 3.3. Contradicted by a vendored text with a source record in this world. Clement's half (the mind is the image of the Word, Protrepticus X, anf02 lines 17943-17947) fits, but the sentence is joined to Athanasius by "So". Minimal fix: "So reason and the power to know God belong to the image itself. Athanasius calls the image a further gift. God did not make us bare, like the beasts. He gave us a share in the power of his Word, so that we are rational."

2. NON-BLOCKING. alx.term.christ, `senses.informational`, sentence 4: "Later tellers such as Eusebius call him the only high priest, the only King, and the chief prophet of the Father." "such as" implies more than one later teller; only Eusebius is cited (HE I.3.8, "the only high priest of all, and the only King of every creature, and the Father's only supreme prophet of prophets", npnf201 lines 7489-7494). The paraphrase of Eusebius is accurate. Fix: "Eusebius, a later teller, calls him the only high priest, the only King, and the chief prophet of the Father." Also note for consistency: `senses.evidential` (unchanged) says Origen "reads the Christ as the Logos incarnate", while the new informational says Origen holds him Christ "as a man, in his human soul, and King by the divine in him" (Comm. John I.30, anf09 lines 21733-21737). They do not contradict, but a listener may hear them as two claims about the same point. Optional fix to evidential: "Origen reads the Christ as the Logos made man, Christ in his human soul and King by the divine in him".

3. NON-BLOCKING. alx.term.eucharistia, `senses.informational`, sentence 3: "He notes the custom, kept by some, that each one of the people takes a part." Stromateis I.1: "as also some in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part. One's own conscience is best for choosing accurately or shunning" (anf02, lines 27353-27358). Clement's point is that each one decides for himself, by conscience; the record's wording can be heard as "everyone takes part", which leans back toward the "whole community" claim the fixer rightly removed. Fix: "He notes the custom, kept by some, of letting each one take his own part, as his conscience judges."

4. NON-BLOCKING. alx.term.fall-descent, `senses.evidential`, sentence 1 against sentence 4: "Origen's own De Principiis carries the account of a fall before the world began" ... "So how much of it is Origen's own is not settled." The text in this world is Rufinus's Latin (Prologue of Rufinus, anf04 lines 22314-22329). "Origen's own" in sentence 1 pre-answers the question sentence 4 leaves open. The rest checks: II.8.4 "these views are not be regarded as advanced by us in a dogmatic manner, but simply as opinions, treated in the style of investigation and discussion" (lines 26761-26764); Rufinus, "his books had been corrupted in numerous places by heretics and malevolent persons" and "taking care not to reproduce those expressions ... which are inconsistent with and opposed to each other" (lines 22322-22329). Fix to sentence 1: "Origen's De Principiis, in the Latin of Rufinus, carries the account of a fall before the world began."

5. NON-BLOCKING. alx.term.logos, `senses.informational`, new sentence: "Origen warns that Word is one title of Christ among many, to be searched out like the rest." Supported: Comm. John I.23, "Though there is a countless number of names which can be applied to our Saviour ... But when they come to the title Logos (Word) ... they are not consistent, and do not, as in the case of the other titles, search out what is behind the meaning of the term" (anf09, lines 21319-21330). The chapter heading's own point, "The Word of God is Not a Mere Attribute of God, But a Separate Person" (lines 21313-21315), is Origen's reason for the warning. As written, "one title among many" can be heard as lowering the term in a record about the term. Fix: "Origen warns that Word must be searched out like his other titles, not taken as a mere word."

6. NON-BLOCKING (consistency). alx.term.theosis, `senses.evidential`, sentence 3: "Origen says that all beyond the Very God is made God by sharing in his divinity." The words match Comm. John II.2 (anf09, lines 22543-22544). But in Origen's sentence "all beyond the Very God" includes the Son: "the first-born of all creation, who is the first to be with God, and to attract to Himself divinity" and "at all times God, not possessing that of Himself" (lines 22546-22558). In a record whose years are 318 to 373, beside alx.term.homoousios ("fully God, not the highest creature"), the voice may be heard to place the Son among those made God by sharing. Origen's line about creatures fits theosis better: "other beings besides the true God, who have become gods by having a share of God" (lines 22566-22568) and "It was by the offices of the first-born that they became gods" (lines 22550-22551). Fix: "Origen says that others become gods by having a share of God, through the Word."

7. NON-BLOCKING. alx.term.transformation, `senses.informational`, sentence 3: "So the soul responds and is changed by its meeting with God, below behavior, in what it actually wants." "So" draws a conclusion about desire from Stromateis VII.7's physician image ("as the physician ministers health to those who co-operate with him ... so also God ministers eternal salvation to those who co-operate", anf02 lines 51070-51073), which says nothing about the level of wanting. Added causal link, mild. Fix: drop "So": "The soul responds and is changed by its meeting with God, below behavior, in what it actually wants."

8. NON-BLOCKING (loci). Kept spoken sentences that stand on passages with no sources entry: anastasis informational on De Inc 44.4-6 (npnf204 lines 18270-18292); arete evidential's Antony clause on Vita Antonii 14 (locus still "(whole)"); fall-descent informational sentence 1 on De Inc 4-6; homoousios personal on Contra Arianos II.70 (npnf204 line 49730). Add exact loci.

Checked and found sound (no finding): allegoria evidential (Philocalia ch. I heading, line 44; Nepos's "Refutation of Allegorists", npnf201 lines 41294-41295; "public examination", line 41354; "three successive days", lines 41357-41359); anastasis personal (De Inc 27.1-2, npnf204 lines 17359-17371); arete all four changes (Stromateis I.20, VI.11, VII.7, VII.10, VII.11 at the lines the notes give; the contradiction the fixer found with Vita Antonii 20, "it is in us and is formed from us", lines 31747-31748, is real); christ informational sentences 1 to 3 (Stromateis V.6 lines 41928-41930; Comm. John I.30 lines 21727-21737) and personal (Paedagogus I.7 lines 19998-19999); eucharistia evidential and personal (Paedagogus I.6 lines 19760-19777, II.2 lines 21714-21717); interpretation (Philocalia XIII line 149; I.11 line 76); theosis informational and Clement sentence (Protrepticus I lines 15350-15351; De Inc 54.3 lines 18743-18744, quoted span exact); transformation evidential (De Inc 14.1-2 lines 16718-16730). Every held claim in these eleven notes was rechecked; I found no over-removal (Philo is vendored in cic/texts but has no source record in this world; Contra Celsum II.31's Jew who assents to the Logos says nothing of Alexandria).

## Dates to restore

None. No AD year or span was removed or changed in the eleven diffs. "at Nicaea in 325" (logos translational) and all `use_note.years` are untouched.

## Rulings on the fixers' unsettled items

- anastasis, informational ("What was dying starts to live, because Life has entered it"): FAIR. De Inc 44.5-6, "it was required that life also should be wound closely to the body, that so the body, by putting on life in its stead, should cast off corruption" (npnf204 lines 18276-18279), and 31.4, "while it died as mortal, it came to life again by reason of the Life in it" (lines 17576-17577). No rewording; add the 44.4-6 locus.
- arete, Vita Antonii locus "(whole)": not a spoken-sentence fault. The Antony clause is FAIR on VA 14 (lines 31601-31616). Make the locus exact.
- fall-descent, informational sentence 1 (fallenness confessed, the ground the Incarnation answers): SUPPORTED on De Inc 4.4-6 (men "turned back to what was not ... bereft even of being", lines 16232-16236) and 8.4 (lines 16438-16441). Add a De Incarnatione sources entry.
- fall-descent, `use_note.years` 203 to 254: policy; under "For the project lead".
- logos, translational "at Nicaea in 325": dates rule; left as is; under "For the project lead".
- homoousios, "The Nicene word (325)" and "writing decades later": dates rule; left as is.
- homoousios, personal ("only God can join us to God"): SUPPORTED. Contra Arianos II.70, "man had not been deified if joined to a creature, or unless the Son were very God" (npnf204 line 49730). Add the locus.

## Second read of unchanged records

Only one unchanged record, so I read it whole: alx.term.homoousios.
- plain_meaning, quick_meaning, false_friend, not_for, means: sound (creed's "of one substance", npnf214 line 2412; De Decretis 18-19 on the unscriptural objection).
- informational: "Later tellers say Athanasius led our church for forty-six years" matches Socrates IV.20, "having governed that church amidst the greatest perils forty-six years" (npnf202 lines 13320-13321). Sound.
- evidential: "every scriptural phrase offered had been accepted by the Arians with a private meaning; the word closed the loophole." De Decretis 19-20: "from God" taken "as belonging to us", and "'like,' and 'always,' and 'power,' and 'in Him,' were, as before, common to us and the Son"; the council wrote "of the essence" so "that no subterfuge should be left open to the irreligious" (npnf204 lines 27874-28060). "every" is a fair summary of the phrases 19-20 list. Sound.
- translational: De Decretis 25, "they did not invent them for themselves ... but spoke what they had received from their predecessors" (lines 28363-28367). "said the opposite" is fair.
- personal: see ruling above.
No faulty sentence found.

## For the project lead

- fall-descent now voices Rufinus as "a later teller". His prologue is from the end of the fourth century, after this world's window. The same pattern is already used for Socrates in homoousios. Whether tellers after the window may be voiced is a policy question.
- Dates: logos "at Nicaea in 325"; homoousios "(325)" and "decades later"; `use_note.years` fields. All left as they were, awaiting your ruling.

## For the build thread: same fault elsewhere

None named in these eleven notes.

## What was searched

- `git diff` base..HEAD for all twelve records; each changed record read whole in the working tree.
- Every passage the notes give, read at the stated lines in: cic/texts/origen_philocalia_lewis1911.txt; npnf201 (Eusebius HE VII.24, I.3); anf09 (Origen Comm. John I.23, I.30, II.2-3); anf02 (Stromateis I.1, I.20, V.6, V.14, VI.11, VII.7, VII.10, VII.11; Protrepticus I, X; Paedagogus I.6, I.7, II.2); npnf204 (De Inc 3.3, 4.5, 8.4, 11, 14, 27, 31, 44, 54; De Decretis 19-20, 25; Contra Arianos II.70; Vita Antonii 20); anf04 (De Principiis I.8.1, II.8.3-4, II.9.7; Rufinus prologue; editor's introduction); npnf202 (Socrates IV.20).
- Searches: "barely create", "further gift" in npnf204 (finding 1); "philo" in anf02 and npnf201, `ls cic/texts | grep philo`, and records/alx/source for a Philo source record (logos held claim); "Logos is the Son of God" in anf04; record-talk word grep over the eleven records.
- Not checked: the unchanged "practice shows across his commentaries" breadth claim in allegoria beyond the passages the notes give; Stromateis II and IV passim loci.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
