# alx full-read fix pass: recheck, round 2, part 16 (world core, honest limits, voice craft)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 state `ef6f6dd8`; base of the pass `6a47f10f`. Read-only; this file is the only write.

VERDICT: REVISE (1 blocking, 2 non-blocking; 9 round 1 findings rechecked, 7 fixed, 1 partly fixed, 1 left for the lead by rule; 0 dates to restore)

The one blocking finding is new in this round. It sits in a sentence the fixer rewrote under "same fault elsewhere": the world core's thin_topics[1] now uses Didymus as its example of a person who could not read and whose words come only through others. Two source records of this world say Didymus wrote many books, and one of them quotes his own words.

## Table of round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | alx.voice.craft, characteristic_concerns[2] | yes | anf02 lines 19264-19270, 19418-19420 (Paedagogus I.6); 28609-28635 (Stromateis I.12); 39234-39238 (IV.15); 41336-41341 (V.3) |
| Finding 2 (blocking) | alx.limit.marriage, statement and use_note.means | partly: statement yes; means lacks "here" (finding 2 below, non-blocking) | anf02 lines 35139-35141, 35436-35441, 36930-36955 |
| Finding 3 (blocking, conditional) | alx.core.alexandria, thin_topics[4].note; also thinness paragraph 3 | yes, true either way | Palladius line 211; npnf202 lines 13668-13677, 13797-13838; npnf203 lines 41452-41464; corpus map lines 3184-3206 |
| Finding 4 (blocking, conditional) | alx.core.alexandria, cautions item 2 | yes, true either way | npnf201 lines 36273-36300; grep of all records/alx for "homil" |
| Finding 5 | alx.limit.f5-women-own-words, sources | yes | npnf214 lines 44137-44141 |
| Finding 6 | alx.limit.material-remains, why_sources_cannot_answer | yes | npnf201 lines 49815, 49839-49842, 49882-49884; npnf204 lines 35398-35470 |
| Finding 7 | alx.voice.craft, characteristic_concerns[4] | yes | core thin_topics[0]-[2]; Palladius lines 215, 241 |
| Finding 8 | alx.core.alexandria, thin_topics[5].note | yes | npnf201 lines 32552-32562 |
| Finding 9 | alx.core.alexandria, sources against caution 4 | left for the lead (policy); not re-raised | n/a |
| Ruling: caution 2 false limit | alx.core.alexandria | yes (same as finding 4) | as finding 4 |
| Extra fix: cautions item 1 | alx.core.alexandria | yes, true | anf02 lines 26360-26373; anf04 lines 37150-37158; Palladius line 211 |
| Extra fix: thin_topics[1].note | alx.core.alexandria | no: new fault (finding 1 below) | npnf203 lines 41452-41464; npnf202 lines 13806-13838, 31950-31964 |
| Dates to restore | none listed | n/a | `git diff 6a47f10f 310dbeba` on all six records: no year, span, `time_window`, `horizon`, `identity` or `use_note.years` changed |

alx.limit.faith-alone-later-frame was not changed in this round (empty diff from `ef6f6dd8`). Its V.6 reading now agrees with alx.voice.craft characteristic_concerns[2].

## How the conditional findings 3 and 4 were judged

The task asked whether the new wording is true whether or not the corpus-mapped files without source records count as "our books".

- thin_topics[4] and thinness paragraph 3: "We do not quote Didymus from his own books. What we tell of him comes from those who knew him, such as Palladius, and from later tellers." This states the world's practice, not what exists. No record in `records/alx` cites a book of Didymus. Palladius knew him (line 211: "I met him four times in all"). Jerome, a source record, calls himself one he wrote for (npnf203 line 41460, "addressed to me"). Socrates is a later teller (npnf202 lines 13668-13677, 13797 ff.). Socrates IV.25 quotes one sentence of Didymus's commentary on Origen (lines 13834-13836, "'For,' says he, 'they are destitute of sufficient penetration'"), but a voice that passes that on quotes Socrates, not Didymus's book. True either way.
- cautions item 2: "We tell his sermons to the people only from a few passages, in the Philocalia and in Eusebius." Also a statement of practice. A grep of every file in `records/alx` for "homil" finds Origen's homilies cited only from the Philocalia and from Eusebius (npnf201); the two other hits are generic words ("commentary and homily"). True either way. It no longer counts what exists.

## Findings

### 1. BLOCKING. alx.core.alexandria, `thin_topics[1].note` (new in this round)

Words: "But their own words come only as others tell them, as Palladius tells the words of blind Didymus, who never learned to read."

The sentence's subject is "those who never learned letters", the simple believers. Its example is Didymus. The world's own source files show Didymus as a learned author whose own written words exist:

- Jerome, De Viris Illustribus 109 (source record alx.source.jerome-de-viris), `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 41452-41462: "becoming blind while very young, and therefore ignorant of the rudiments of learning, displayed such a miracle of intelligence as to learn perfectly dialectics and even geometry ... He wrote many admirable works: Commentaries on all the Psalms ... one book On the Holy Spirit, which I translated in Latin".
- Socrates IV.25 (source record alx.source.socrates-historia-ecclesiastica), `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 13806-13836: "instructed in all the learning of the age"; "He made himself master of the principles of grammar and rhetoric"; "he composed several treatises in exposition of them, besides three books on the Trinity"; then it quotes his own written words: "'For,' says he, 'they are destitute of sufficient penetration to comprehend the profound wisdom of that extraordinary man.'"
- Sozomen III.15, same file, lines 31966-31968: "It is said that he learned the letters of the alphabet by means of tablets in which they were engraved, and which he felt with his fingers". This contradicts "who never learned to read" as a flat statement in the voice. The sentence gives Palladius only the telling, not the claim.

So the example says the opposite of what the sentence needs. Didymus's words come through Palladius because the world does not quote his books, not because he could not read. The example also brings back the question the fixer meant to avoid: Didymus's own On the Trinity is corpus-mapped (`cic/corpus-map/alexandria-catechetical.yaml` lines 3184-3206), and Jerome and Socrates name it. The note is passed to the turn as grounding, so the voice may tell a participant that Didymus is a case of an unlettered believer with no words of his own.

Fix: drop the example. "The texts we speak from were written by people who could read. Clement speaks to those who never learned letters, and Origen says the simple were more than the learned among the converts. But their own words come only as others tell them."

The Palladius IV locus in `sources` ("Didymus had never learned to read nor gone to school") is a fair gloss of line 211 and may stay; it attributes the words to Palladius.

### 2. NON-BLOCKING. alx.limit.marriage, `use_note.means`

Words: "We have Clement's book on marriage only in a later Latin form, so we give its heart: marriage was good and the body was not scorned."

The `statement` now says "We have that book here only in a later Latin form", and "here" ties the limit to the books at hand. `use_note.means` drops "here", so it can still be heard as saying Clement's book came down only in Latin. "later Latin form" softens this, and no vendored file has a Greek Stromateis III, so it is not a false limit. The two fields should match. "marriage was good" stands on III.17, anf02 line 36950: "Potest ergo honestum ac moderatum matrimonium illius quoque ligni esse particeps".

Fix: "We have Clement's book on marriage here only in a later Latin form, so we give its heart: marriage was good and the body was not scorned."

### 3. NON-BLOCKING. alx.limit.marriage, `sources[0].locus` (new words)

Words: "the Latin keeps some of Clement's Greek words untranslated (same file, lines 35438-35441)".

The Greek words at those lines (σῆμα, σημαίνει) belong to a pun Clement quotes from Plato. Line 35436 reads: "Plato autem in Cratylo, Orpheo tribuit eum sermonem". They show the Latin is a rendering of a Greek text, which is the point, but they are Plato's words in Clement's book. The field is not spoken.

Fix: "the Latin keeps some Greek words of Clement's text in Greek (same file, lines 35436-35441)".

## New and changed sentences checked with no fault

- alx.voice.craft characteristic_concerns[2]: "all who are baptized are made perfect, not just a few who boast, yet the deeper knowledge is kept for the few who are trained for it". Both sides of the fixed shape stand. Equality: Paedagogus I.6, anf02 lines 19292-19293 ("Being baptized, we are illuminated ... being made sons, we are made perfect") and 19418-19420 ("all who have abandoned the desires of the flesh are equal and spiritual before the Lord"). "a few who boast" rests on line 19268 ("those who are inflated on account of knowledge"). Knowledge for few: IV.15, lines 39236-39238 ("'But knowledge (gnosis) is not in all,' being communicated to few"); "trained" rests on I.12, lines 28622-28623 ("untrained hearers") and 28634-28636 ("to deliver them to whom it is requisite; but not enjoining us to communicate to all"). No "knowledge for all" and no "not an elite". New Stromateis locus has exactly `source_id`, `locus`, `license`.
- alx.voice.craft characteristic_concerns[4]: "In them, women, those who could not read, and the villages are seen through other people's telling." Agrees with core thin_topics[0] and [2] and cautions item 1. True as scoped to "the books we speak from".
- alx.core.alexandria cautions item 1: "The texts we speak from were all written by people who could read and write. Those who could not read are spoken to and spoken of in them, but their own words come only as others tell them." Spoken to: Paedagogus III.11, anf02 lines 26364-26369 ("It is said, I have not learned letters ... it is taught without letters"). Spoken of: Contra Celsum I.27 (ANF ch. XXVII), anf04 lines 37154-37156 ("the simple and ignorant necessarily outnumbered the more intelligent"). Dropping "Greek" corrects a false limit (the Latin Origen on Romans and the Syriac Life of Antony are texts the world speaks from). "Never turn what these texts show into what all Egypt was" kept.
- alx.core.alexandria thin_topics[1], first two sentences: supported by the same lines. "the learned" for "the more intelligent" is fair synthesis.
- alx.core.alexandria thin_topics[5]: "Eusebius keeps one line the boy Origen wrote to his father." npnf201 lines 32557-32561: "he sent to his father an encouraging letter on martyrdom ... 'Take heed not to change your mind on our account.'" The quoted locus words match exactly.
- New loci in the core: Paedagogus III.11 (anf02 lines 26362-26373, book III chapter XI, heading line 26361); origen-contra-celsum I.27 (anf04 lines 37153-37158, inside the div titled "Chapter XXVII" at line 37140); Palladius IV line 211; Eusebius VI.2 lines 32558-32562. All exist and say what the loci say. Each new entry has exactly `source_id`, `locus`, `license`.
- alx.limit.f5-women-own-words locus: npnf214 lines 44137-44141 hold Question VI and its answer.
- alx.limit.material-remains: "the meeting places of Alexandria and Egypt only in passing". Eusebius HE X.4 (Tyre) no longer breaks it. Tested against Athanasius, Apologia ad Constantium 14-15 (npnf204 lines 35398-35470), which tells of the crowded small churches and the unfinished great church at some length but does not describe the buildings. The sentence holds, narrowly. The field is stripped at compile.
- alx.limit.marriage statement: "We have that book here only in a later Latin form." True; editors' note anf02 lines 35139-35141 ("the Editors have deemed it best to give the whole of this book in Latin"). "not in English" is gone. No modern name or "modern" in a spoken field.

## Self-consistency after the fixes

- alx.core.alexandria read whole. Apart from finding 1, thin_topics, thinness and cautions now agree: practice-scoped limits ("we speak from", "we do not quote", "we tell ... only from"). Finding 9 (caution 4 against Palladius and Socrates) still stands as the lead's matter.
- alx.voice.craft read whole; concerns [2] and [4] agree with the core and with alx.limit.faith-alone-later-frame.
- alx.limit.marriage read whole; statement and means differ only as in finding 2.
- No emic spoken field in the six records holds "modern", a modern scholar's name, or a year after 400.

## What was searched

- `git diff ef6f6dd8 310dbeba` and `git diff 6a47f10f 310dbeba` for all six records; each changed record read whole at HEAD; the "Round 1 review fixes" section of each fixer note.
- anf02 (Clement): Paedagogus I.6 lines 19262-19296, 19412-19422; III.11 lines 26360-26375; Stromateis I.12 lines 28609-28636; III header 35137-35142 and lines 35436-35442; IV.15 lines 39232-39239; V.3 lines 41334-41342; grep "boast", "puffed" near Paedagogus I.6.
- anf04 Contra Celsum I.27, lines 37140-37160 and chapter heading.
- npnf201 Eusebius VI.2 lines 32552-32563.
- npnf202: Socrates IV.25 lines 13797-13866; Sozomen III.15 lines 31946-31990; grep "Didymus" across the file.
- npnf203: grep "Didymus"; Jerome De Viris 109 lines 41448-41466; Theodoret IV.26 lines 15037-15080.
- npnf204: grep "Cæsareum", "great church", "Theonas"; Apologia ad Constantium 14-15, lines 35398-35470; grep "letters" in the Vita Antonii range (no example of Antony found worth proposing).
- npnf214 lines 44137-44141. Palladius, Lausiac History, lines 209-211.
- `cic/corpus-map/alexandria-catechetical.yaml`: grep "Didymus" (rows at lines 3184-3206, 5205-5225, 8305-8320); grep for Antony's letters (none mapped). `cic/texts/` file list for Clement, Didymus, Antony and Pachomius files (no Greek Stromateis vendored).
- `records/alx`: grep "homil" in every record (for caution 2); list of source records.
- Greek and Latin: the Greek words in the Stromateis III Latin were read in place; no Greek Clement or readable Greek Didymus is vendored.
- Not checked: the text of the Mingarelli Didymus file and the corpus-mapped homily files beyond their map rows.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
