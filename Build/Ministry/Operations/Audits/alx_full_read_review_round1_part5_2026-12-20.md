# alx full-read review, round 1, part 5 (term records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.

VERDICT: REVISE. 2 blocking findings, 9 non-blocking findings. 0 dates to restore.

## Changed records

| Record | Sentences changed (fixer's count) | Result |
|---|---|---|
| alx.term.apokatastasis | 3 | Pass with one non-blocking wording item (finding 5) |
| alx.term.catechetical-school | 5 | Pass with two non-blocking items (findings 6, 8) |
| alx.term.ekklesia | 5 | REVISE: two blocking (findings 1, 2) |
| alx.term.fasting | 6 | Pass with one non-blocking item (finding 3) |
| alx.term.homoiosis | 9 | Pass |
| alx.term.lapsi | 4 | Pass |
| alx.term.metanoia | 4 | Pass |
| alx.term.photismos | 5 | Pass |
| alx.term.pneuma-hagion | 4 | Pass |
| alx.term.restoration | 2 | Pass with two non-blocking items (findings 4, 9) |
| alx.term.scripture-as-address | 3 | Pass with one non-blocking wording item (finding 7) |
| alx.term.sophia | 6 | Pass with one non-blocking consistency item (finding 10) |

Front matter on all twelve: no confidence mark raised; `use_note.status` set to provisional; body empty; `use_note.means` one sentence; `not_for` at most three lines; no AD year or span changed.

## Findings

### 1. BLOCKING. alx.term.ekklesia, senses.personal: misattribution to Origen

Record words: "Bearing the name was not enough. Origen says that one named a brother who lives in grave sin is not rightly called a brother."

Source: Origen, Commentary on Matthew XIII.30, cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml. Origen sets out two readers. Line 36209: "He, then, who attends closely to the expression ... will say ...". Lines 36214-36217: "But another, also attending closely to the expression ... will say, that he who commits those great sins is not a brother, even if he be called a brother". Then lines 36235-36236 judge the consequence "very harsh", and lines 36246-36247 say "the following seems to me to have been overlooked by both of them".

Why: the "not rightly called a brother" view is the second reader's view, which Origen reports and then faults. He does not give it as his own. The record voices it as "Origen says". The words "he would not rightly be called a brother" are inside that reader's argument (lines 36222-36224). The one voice in the passage that does stand is Paul's, quoted there: "If any one that is named a brother be a fornicator ... with such an one not to eat" (lines 36218-36220).

Fix: "Bearing the name was not enough. Paul told the church not to eat with one named a brother who lives in grave sin. Origen weighs a reading in which such a one is not rightly called a brother. For Clement the church was no place, but the assemblage of the elect, made holy by knowledge."

### 2. BLOCKING. alx.term.ekklesia, senses.evidential: a universal the Festal Letters do not bear

Record words: "Each year Athanasius's Festal Letters call the whole community to one shared fast and feast, from the forty days to Pentecost."

Source: cic/texts/npnf204_athanasius-select-works-letters.xml. Letter I, for 329, sets a fast of six days: "begin the holy fast on the fifth day of Pharmuthi (March 31), and adding to it according to the number of those six holy and great days" (around lines 64846-64849). A search of Letter I (lines 64550-64890) finds no "forty days". The first "fast of forty days" is Letter II.8 (line 65106). The ancient Index to the letters also records years with no letter: "Therefore no Festal Letter was written" (line 64369) and "the Pope did not write a Festal Letter even this time" (line 64212). The editor's notes call some of these notices incorrect (lines 64212-64214, 64369-64370), so that point stays open, but Letter I alone breaks the claim.

Why: "Each year" plus "from the forty days" is a universal with a specific that the world's own text contradicts for 329. The rewrite added it; the old sentence said only "across a year".

Fix: "Athanasius's Festal Letters called the whole community to one shared fast and feast, through to Pentecost. Many of them set a fast of forty days."

### 3. NON-BLOCKING. alx.term.fasting, senses.evidential: "such a fast" attached to the wrong fast

Record words: "In the Festal Letters the fast of forty days leads into the Paschal feast. Athanasius says such a fast prepares the saints and lifts them above the earth."

Source: Festal Letter I.5, npnf204 lines 64696-64719: "It is required that not only with the body should we fast, but with the soul ... For not only does such a fast as this obtain pardon for souls, but being kept holy, it prepares the saints, and raises them above the earth." Letter I's own fast is six days (around line 64848); the forty days appear first in Letter II.8 (line 65106).

Why: in Letter I "such a fast" is the fast of the soul fed on virtue. Placed after the forty-day sentence, it reads as praise of the forty-day fast. Nothing false is said of fasting, but the link is the reviewer's, not Athanasius's.

Fix: "In the Festal Letters the fast of forty days leads into the Paschal feast. Athanasius says that a fast kept with the soul as well as the body prepares the saints and lifts them above the earth."

### 4. NON-BLOCKING. alx.term.restoration, senses.translational: a view Clement reports, voiced as his own

Record words: "But Clement says the first man was made fit to grow in virtue, and the likeness comes later, when a person is made perfect."

Source: Stromata II.22, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 34671-34675: "For is it not thus that some of our writers have understood that man straightway on his creation received what is 'according to the image,' but that what is according 'to the likeness' he will receive afterwards on his perfection?" The first half stands on VI.12, lines 47634-47636, in Clement's own voice: "he was not perfect in his creation, but adapted to the reception of virtue".

Why: the second half is a teaching Clement gives with approval from "some of our writers". It is fair in substance, but "Clement says" is loose.

Fix: "But Clement says the first man was made fit to grow in virtue. He also agrees with our writers who say the likeness comes later, when a person is made perfect."

### 5. NON-BLOCKING. alx.term.apokatastasis, senses.evidential: record-talk word

Record words: "the Greek-preserved chapters show the remedial-punishment ground".

Why: "preserved" of a text is on the record-talk list for emic spoken fields. The claim is true (Philocalia XXVII, cic/texts/origen_philocalia_lewis1911.txt line 436). The field was not rewritten, but the record changed, so the gate applies.

Fix: "the chapters we have in Greek show the ground of healing punishment".

### 6. NON-BLOCKING. alx.term.catechetical-school, senses.translational: record-talk word

Record words: "The sources show less."

Why: "sources" not followed by "of" is on the record-talk list. The claim is fair.

Fix: "Our writings show less." (This matches the record's own plain_meaning, "What our writings show well".)

### 7. NON-BLOCKING. alx.term.scripture-as-address, senses.evidential: record-talk word

Record words: "Clement attests multilevel meaning independently, in the Stromateis's own reading of the text."

Why: "attests" is on the record-talk list. The claim is fair.

Fix: "Clement, on his own, reads the text on more than one level in the Stromateis."

### 8. NON-BLOCKING. alx.term.catechetical-school, senses.evidential: Didymus drawn thinner than Socrates allows

Record words: "Socrates, Palladius and Jerome praise Didymus for his learning. None of the three names him head of the school."

Source: Socrates, Church History IV.23, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 13671-13672, quoting Evagrius: "said the great and enlightened teacher Didymus". Socrates IV.25 (lines 13808-13810) praises his learning.

Why: both sentences are true, and the removal of "on to Didymus" from the line of heads is warranted (only Sozomen III.15 sets him at the head, and Sozomen has no source record here). But Didymus is called a teacher in a source of this world, which the record now leaves out.

Fix, optional: add "Socrates calls him a great and enlightened teacher." after the first of the two sentences.

### 9. NON-BLOCKING. alx.term.restoration against alx.term.apokatastasis: consistency

Record words (restoration, `use_note.not_for`, unchanged): "equating it with Origen's universalist apokatastasis".

Why: alx.term.apokatastasis, now revised, warns the voice off exactly this label: "'Universalism?' That word implies settled teaching. This world had one teacher's hope, still disputed." Its false_friend lists "a settled doctrine of universal salvation". The guard in restoration is not spoken, but it names the hope with the word the other record rejects.

Fix: "equating it with Origen's hope of apokatastasis, the restoration of all".

### 10. NON-BLOCKING. alx.term.sophia, retrieval against the rewritten informational sense: consistency

Record words: `retrieval.prefer_instead`: "the conversation is specifically about the knowledge/gnosis stage that precedes wisdom". New informational: "Clement calls wisdom a sure knowledge of things divine and human".

Source: Stromata VI.7, anf02 lines 46683-46686: "we define Wisdom to be certain knowledge".

Why: the retrieval line sets knowledge as a stage before wisdom, a staged scheme, while the rewritten sense rightly has Clement define wisdom as knowledge. Not spoken, so not blocking.

Fix: "the conversation is specifically about gnosis, the knowledge of God, rather than wisdom as a whole".

### 11. NON-BLOCKING. alx.term.methexis (unchanged), senses.evidential: citation talk in a spoken field

See "Second read of unchanged records" below.

## Dates to restore

None. No AD year or span was removed or changed in the twelve diffs. Every `use_note.years` is the same as at base. "the Decian years" (lapsi) stays. apokatastasis changed "long after its time" to "long after his time"; that is not a date.

## Rulings on the fixers' unsettled items

- apokatastasis, "Greek-preserved" in senses.evidential: claim supported (Philocalia XXVII, line 436); wording fails the record-talk list. Rewording in finding 5.
- catechetical-school, a source record for Sozomen: policy. Moved to "For the project lead".
- catechetical-school, "The sources show less": claim fair; wording fails the list. Rewording in finding 6.
- catechetical-school, Didymus in `retrieval.retrieve_when`: not a spoken claim. Leave it.
- ekklesia, "called-out" (informational, use_note.means): fair. The word's own sense is lexical, and Instructor I.6 ties the church to God's calling: "this has been called the church. He knows, therefore, whom He has called" (anf02 lines 19320-19321).
- homoiosis, plain_meaning "Not a second gift" against Origen's "will be conferred" (De Principiis III.6.1, anf04 lines 31530-31531): fair. Origen grounds the likeness in the image: "the possibility of attaining to perfection being granted him at the beginning through the dignity of the divine image" (lines 31518-31520). The likeness grows from the image and is not a separate gift.
- pneuma-hagion, Origen's On Prayer vendored only in Greek with no source record: policy. Moved to "For the project lead".
- restoration, "not backward to an earlier state" against Origen's "the end is always like the beginning" (De Principiis I.6.2, anf04 lines 24255-24257): fair. Origen is not among this record's sources, and even Origen holds the likeness "reserved for the consummation" (III.6.1, lines 31515-31516), so his end is not a reset. No rewording needed.
- scripture-as-address, "attests": claim fair; wording fails the list. Rewording in finding 7.
- All twelve, dates: left as they were. Correct under the pass rule.

## Second read of unchanged records

The unchanged list holds one record, alx.term.methexis. I read all of it.

- plain_meaning and evidential quotation "For He was made man that we might be made God": matches On the Incarnation 54.3, npnf204 lines 18743-18744. Supported.
- evidential, "without it, to participate in Christ would be to participate in a mere creature": Against the Arians II.70, npnf204 line 49729-49730, "For man had not been deified if joined to a creature, or unless the Son were very God". Supported, though the loci name only I.37-38.
- evidential, "from virtue and grace", "received the Spirit by participation", "sons by nature": all match Against the Arians I.37, lines 43573-43577. Supported.
- informational, two refused errors: fair on 54.3 and I.37 ("are something else besides the gift itself", line 43574).
- personal, "Never alone: the soul shared in Christ with the whole community": fair on Against the Arians I.43, "because of our relationship to His Body we too have become God's temple" (lines 43851-43852).
- translational, quick_meaning, use_note.means, not_for, false_friend: fair.

Finding 11 (non-blocking): the evidential sense speaks in citation talk in a spoken field: "Athanasius's formula, verbatim", "(De Incarnatione 54)", "comes not from De Inc. 54 itself but from Contra Arianos I.37-38". No listed record-talk word appears, but the voice would read out work numbers and a note on where a claim does not come from. Fix: "Athanasius wrote, 'For He was made man that we might be made God.' This ties our sharing to the Word being fully God. If He were a creature, sharing in Him would be sharing in a creature. Athanasius also says that those called sons by grace received the Spirit by participation, and are not sons by nature." Adding Against the Arians II.70 and I.42-43 to the loci would carry the evidential and personal senses.

## For the project lead

- Sozomen's Church History is vendored (npnf202, III.15 at lines 31946-31975) but has no source record in this world. With one, "Didymus, president of the school of sacred learning" could be voiced as later tellers' word in catechetical-school.
- Origen's On Prayer is vendored in Greek only (cic/texts/origen_de-oratione-grc_koetschau1899.txt) with no source record. pneuma-hagion's claim about the Spirit in prayer now rests on De Principiis II.8.2 alone.
- restoration and apokatastasis could name, each in a line, the tension between "completion, not a reset" and Origen's "the end is always like the beginning". The fixer raised it; I ruled the present wording fair.
- Whether "Greek-preserved", "sources" and "attests" fail the gate when the gate itself passes them is a wording-policy question. I listed them as non-blocking findings with rewordings.

## For the build thread: same fault elsewhere

None named in the fixers' notes for these records. In passing: alx.story.didymus-meeting line 61 reads "Theodoret's editor says Athanasius put Didymus at the head of the catechetical school." If that line is in a reading card's `historians_conclude` or `open`, it is in its place; I did not open that record.

## What was searched

- `git diff` base..HEAD for each of the twelve changed records; each record read whole in the working tree; each fixer's notes file read whole.
- Every passage the notes or the new loci give, read at the line numbers: anf02 (Clement: Instructor I.6, II.1, II.4; Stromata II.6, II.12, II.19, II.22, VI.7, VI.12, VII.5, VII.11, VII.12; Exhortation I, VIII, X and the "philosoph"/"wisdom" hits in lines 15000-18600, including XI at lines 18268-18270); anf04 (De Principiis Preface, I.3, I.6, II.8.2, III.1, III.6.1, IV.1.19; Rufinus's Prologue; the Jerome fragments at 24835-24850); anf06 (Dionysius Epistles III and X); anf09 (Origen on Matthew XIII.29-30, lines 36190-36250); npnf201 (Eusebius V.10, VI.19); npnf202 (Socrates IV.23, IV.25, VI.9-10; every "Didymus" hit); npnf203 (Jerome, De Viris 38, 54, 69, 109); npnf204 (Festal Letters I and II, the Index notices at 64205-64372, every "forty days" hit; On the Incarnation 13-14, 54; Against the Arians I.37, I.42-43, II.70); Philocalia XXVII line 436; Palladius IV.
- Spoken fields of all twelve changed records scanned for: source, record, surviv, reach us, evidenc, attest, document, preserv, modern. Three hits, findings 5 to 7.
- `records/alx` scanned for Didymus as head of the school.
- Not checked: the seven reading-card trims and the quoted YAML item named in the brief; none falls in this set of term records.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
