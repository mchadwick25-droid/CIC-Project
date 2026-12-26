# ijc full-read fix pass: independent review, round 1, part 8

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`.
Set: seven changed story records and one unchanged demonstration record (`ijc.demo.argued-about`).

VERDICT: REVISE (3 blocking, 3 non-blocking, 0 dates to restore)

| Record | Sentences changed (spoken or front matter) | Result |
|---|---|---|
| ijc.story.emperor-builds-another-basilica | 1 (`tellable_as`) plus one locus clause | Pass |
| ijc.story.emperor-penance | 3 (`text` 1, `telling` 1, `absent_detail` rewritten) plus one locus clause | Revise (finding 3; finding 5 non-blocking) |
| ijc.story.eutropius-at-the-altar | 6 (`text` 2, `telling` 2, `modern_contrast`, `not_for`) plus two new `sources` entries | Revise (finding 2) |
| ijc.story.letter-that-outranked-a-council | 8 (`text` 4, `tellable_as`, `means`, `modern_contrast`, `absent_detail`) plus two new `sources` entries | Revise (finding 1; finding 4 non-blocking) |
| ijc.story.tome-that-would-not-bend | 2 (`text`) | Pass |
| ijc.story.vigil-in-basilica | 2 (`text` 1, `modern_contrast`) plus one new entry and one locus clause | Pass |
| ijc.story.vision-and-alliance | 2 (`text` 1, `telling` 1) plus one new `sources` entry | Pass (entry 52 fixed) |

All seven: `use_note.status` is now `provisional`; the body is empty; `means` is one sentence; `not_for` has at most four lines; no confidence mark was raised; every new `sources` entry has `source_id`, `locus` and `license: public-domain`, the value every other ijc entry for that source carries (socrates-he 19, sozomen-he 16, eusebius-historia-ecclesiastica 6, lactantius-de-mortibus 8). No duplicate entry. No new entry for `ijc.source.auxentius-letter-ulfila`. No new quoted span of eight words or more. No new archivist wording in a changed spoken sentence.

## Findings

### 1. BLOCKING. ijc.story.letter-that-outranked-a-council, `sources`, new entry outside the source record's scope

New entry: `source_id: ijc.source.eusebius-historia-ecclesiastica`, `locus: V.24 (npnf201 lines 31304-31672; Victor of Rome tries to cut off the churches of Asia from communion, line 31415)`.

The source record limits its scope. `records/ijc/source/ijc.source.eusebius-historia-ecclesiastica.md` line 17: "Books VIII-X - the persecution's end, the toleration edicts, and the alliance's first decade; earlier books used only as background". Its body: "This record licenses Books VIII-X for the imperial-alliance material only; the two worlds' uses do not overlap", and Books V-VII are registered by the Alexandria world. Book V.24 is outside this world's license.

The passage itself is real (npnf201 line 31415: "Thereupon Victor, who presided over the church at Rome, immediately attempted to cut off from the common unity the parishes of all Asia"). It rightly shows that the old ranking "our earliest surviving example of the claim" was false. Under rule (a) the corrected words stand ("It is the earliest such claim from our own years", and the same in `tellable_as`, `means` and `modern_contrast`). But under rule (b) a new `sources` entry that cites a passage outside the record's stated scope is blocking. The "used only as background" clause does not license a citation that grounds a spoken sentence.

Fix: take the entry out. Keep the corrected ranking. List Eusebius HE V.24 (line 31415) and VII.5 (line 39448, Stephen) for the project lead as a possible widening of the source record.

### 2. BLOCKING. ijc.story.eutropius-at-the-altar, `telling` (recorded), ambiguous "he"

New words: "Eutropius left the church and was taken, and John preached a second time, about that too. Later he was executed."

The nearest man named before "he" is John. A listener can hear that John was executed. The passages say Eutropius was: Socrates VI.5, npnf202 lines 17361-17362, "Eutropius, though bearing the consulate, was decapitated"; Sozomen VIII.7, npnf202 lines 43137-43138, "Eutropius soon after paid the penalty of his impious plan, and was beheaded". The `text` field already says it plainly ("Later Eutropius was executed."). The reorder itself was warranted: Homily II was preached after his capture, npnf109 line 17867, "After Eutropius having been found outside the Church had been taken captive". Removing "exiled" was warranted too (only the 1889 editor says it, npnf109 lines 17569-17570, "he was captured and conveyed to Cyprus").

Fix (one word in the recorded telling): "Later Eutropius was executed."

### 3. BLOCKING. ijc.story.emperor-penance, `absent_detail`, new limit is itself too narrow

New words: "Theodosius's own inward state we know only as these later tellers give it." ("these later tellers" are Sozomen and Theodoret, named in the sentence before.)

Two vendored texts with source records in this world speak to his mind and are not "these later tellers":
- Ambrose's own letter, cited by this record and by this same field one sentence later: Ep. LI.6, npnf210 lines 44077-44079, "that which you yourself show by revoking it too late you consider to be grave".
- Paulinus, Life of Ambrose 24, `paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 4369-4371: "When the most merciful emperor heard this he so took it to heart that he did not scorn public penance".

The old limit ("no account we have can give") was rightly softened, since Theodoret gives his tears and words. But the new limit names a narrower set of witnesses than the texts hold. That is a false limit.

Fix: "Theodosius's own inward state we know only through what others wrote of him."

### 4. NON-BLOCKING. ijc.story.letter-that-outranked-a-council, `absent_detail`, gist told as the voice's own claims

New words: "Julius answers it, and a later teller, Sozomen, gives its gist. Rome was owed honor as the school of the apostles. The East should not take second place. And Julius had insulted their synod."

Each claim is in Sozomen III.8, npnf202 lines 31264-31275: "They confessed in this epistle, that the Church of Rome was entitled to universal honor, because it was the school of the apostles"; "the second place in point of honor ought not to be assigned to them"; "expressed their indignation against him for having insulted their Synod". The NPNF note at Apol. c. Ar. 21 (npnf204 lines 22900-22908) ties this letter to Soz. iii. 8. So the content is right. But three bare sentences in the voice can be heard as the voice saying that Rome was owed honor and that Julius did insult the synod.

Fix: "Their letter granted Rome honor as the school of the apostles. It said the East should not take second place. It said Julius had insulted their synod."

### 5. NON-BLOCKING. ijc.story.emperor-penance, consistency with Paulinus

`text`: "Two church historians, Sozomen and Theodoret, say Theodosius did it." `absent_detail`: "Sozomen and Theodoret tell that, and the penance's form and length, decades afterward."

Neither sentence says "only", so neither is false. But Paulinus, Life of Ambrose 24 (lines 4359-4371) also tells the exclusion, the exchange over David ("You who have followed him as he sinned, follow him as he corrected himself") and the public penance. `ijc.story.vigil-in-basilica` names Paulinus for the vigil. The record does not cite Paulinus. It could be stronger, and the two records would then agree on who tells what.

Fix (optional, outside the telling): add a `sources` entry for `ijc.source.paulinus-vita-ambrosii` (Life 24, lines 4359-4371, license public-domain) and in `absent_detail` write "Paulinus, Sozomen and Theodoret tell that".

### 6. NON-BLOCKING. Notes file for ijc.demo.argued-about, wrong chapter

The notes say: "the creed read at Seleucia, Socrates II.40, ... lines 9534-9566". Those lines are the Constantinople synod of 360 confirming the Ariminum creed (npnf202 lines 9520-9525: "the partisans of Acacius remained for a considerable time at Constantinople and held another Synod ... these confirmed the creed read at Ariminum"), that is Socrates II.41. The record's sentence still stands (see Second read). Notes only; no record change.

## Dates to restore

None. No AD year or span was removed or changed in this set. The diffs show every year and span ("314", "330", "Sixteen years later", "390", "decades later", "399", "341", "Victor around 190, Stephen in 256", "451", "Three weeks later", "386", "Within a year", "312") as it was.

## Rulings on the fixers' unsettled items

- emperor-builds-another-basilica, dates (314, 330, "Sixteen years later", "within a century"): policy; for the project lead.
- emperor-builds-another-basilica, `modern_contrast` "Both halves of this world's record are true at once": true in substance (Augustine's Correction of the Donatists has a source record); archivist wording in a field that speaks to today's hearer. For the project lead. If reworded: "Both halves of what this world tells are true at once."
- emperor-penance, dates (390, "decades later"): policy; for the project lead.
- emperor-penance, telling quote "I, I say, have no reason to charge you with defiance, but I have reason to fear": fair. Ep. LI.13 (npnf210) reads "I, I say, have no cause for a charge of contumacy against you, but have cause for fear". Same sense, plainer words; Ambrose wrote Latin. Leave the recording.
- emperor-penance, "contemporary record" in `modern_contrast`, "corroborated", "attested in the scholarship" in `narrative_tier_justification`: wording only, not spoken by the voice as its own evidence talk in a changed sentence. For the project lead.
- eutropius-at-the-altar, dates (399): policy; for the project lead.
- eutropius-at-the-altar, "Arcadius": supported. Socrates VI.1, npnf202 line 16989: "Thus Arcadius assumed the government of the East". Eutropius was his chamberlain in his reign (Socrates VI.5).
- eutropius-at-the-altar, "the Great Church": fair. Socrates names Constantinople's "great church called Sophia" (npnf202 lines 6438, 9728); Socrates VI.5 has John preaching from his pulpit over Eutropius. No passage on Eutropius uses the name; it is the bishop's church.
- letter-that-outranked-a-council, dates (341, 190, 256, "years later"): policy; for the project lead.
- letter-that-outranked-a-council, what "our own years" opens from: supported. `records/worlds/ijc.yaml` line 4: `time_window: {start: 312, end: 452}`. I found no Roman bishop's own claim to lead in the vendored texts between 312 and 341. Optatus Appendix IV (line 7112) is a letter of the Arles bishops to Silvester, not Rome's own claim.
- tome-that-would-not-bend, dates (451, 10 and 31 October, "Three weeks later"): policy; for the project lead.
- tome-that-would-not-bend, the `sources` entry with `source_id: ijc.force.chalcedon-failed-consensus` and locus "known through standard scholarship, not witnessed in the vendored extracts": contradicted. npnf214 lines 22509-22515: "Since the most religious bishops of Egypt have postponed for the present their subscription to the letter of the most holy Archbishop Leo ... ask to be excused until the ordination of the new bishop of the metropolis of Alexandria". The extract shows postponement, not outright rejection. Not a spoken field; for the project lead. A true locus would be: "Egyptian bishops postpone their subscription to Leo's letter (npnf214 lines 22505-22536)", under `ijc.source.chalcedon-acts`.
- tome-that-would-not-bend, "This world's own record" and "this record's own ending" in `modern_contrast`: wording only; for the project lead.
- vigil-in-basilica, dates (386 against the edition's 385): policy; for the project lead.
- vigil-in-basilica, telling quote "I cannot give up the basilica, but I must not fight": fair. Ep. XX.19 (npnf210 line 41755) reads "I cannot surrender the basilica, but I may not fight". Same sense. Leave the recording.
- vision-and-alliance, dates ("Within a year", "decades", 312): policy; for the project lead.
- vision-and-alliance, "Within a year, toleration was law": fair, not contradicted. Lactantius ch. XLVIII (anf07 lines 10676-10700) gives the Milan edict "that the Christians and all others should have liberty". Galerius's edict of 311 (Lactantius ch. XXXIV) came earlier, so a hearer may think toleration began only then. That is a question for the project lead, not a fault in the words.
- vision-and-alliance, "this world's own record" in `modern_contrast`: wording only; for the project lead.
- demo.argued-about, spans ("half a century", "roughly two decades"): policy; for the project lead.
- demo.argued-about, a term record as the only `sources` entry: policy; for the project lead.

## Second read of unchanged records

The unchanged list has one record, so I read it: `ijc.demo.argued-about`. No finding.

- "the Son is like the Father, as the scriptures say": Socrates II.37, npnf202 line 8557 ("like to the Father who begat him, according to the Scriptures") and lines 8588-8590 ("we say that the Son is in all things like the Father, as the Holy Scriptures affirm").
- "It refused both 'of one substance' and 'of a different substance' as words scripture itself does not use": fair synthesis. Socrates II.37, lines 8581-8588: "substance ... should be wholly abolished ... since the divine Scriptures have nowhere spoken concerning the substance of the Father and the Son"; the same in II.41, lines 9561-9566. Acacius at Seleucia (II.40, lines 9322-9327) rejects homoousion and homoiousion "as expressions which are not found in the Scriptures" and anathematizes the anomoion. Barring every substance word bars "of a different substance".
- "bishops who confessed the Son of one substance ... were the ones removed and exiled": Socrates II.37 (those who would not subscribe were ejected) and Book IV under Valens. Supported.
- "We must tell you what we cannot give you: that confession's own fullest account of itself. Almost everything we can tell of it comes through the very side that eventually defeated it.": true. The creeds are given in their own words (Socrates II.37, II.41), and the record does not deny that. It speaks of the fullest account, not of all self-testimony, and the creeds reach us inside Socrates, Sozomen, Athanasius and Hilary. It does not repeat the false "one piece of Homoian self-testimony" line.
- "'Arian' is not a fair word for what we are about to tell you": the voice's own judgment. The world's own historians use "Arian" freely. See "For the project lead".

## For the project lead

- Possible widening of `ijc.source.eusebius-historia-ecclesiastica`: Book V.24 (npnf201 line 31415, Victor) and VII.5 (line 39448, Stephen), now registered to the Alexandria world. They ground the corrected ranking in the Julius story (finding 1).
- `ijc.demo.argued-about`: "'Arian' is not a fair word" is a judgment the world's own fifth-century writers did not share (Socrates, Sozomen and Theodoret call the Homoians Arians). Whether the voice may say it is a policy question about the required Homoian turn.
- Archivist wording left in unchanged `modern_contrast` fields of this set: basilica ("this world's record"), penance ("contemporary record"), tome ("This world's own record", "this record's own ending"), vision ("this world's own record"). These fields speak to today's hearer. Rule on whether the 2026-12-16 ruling reaches them.
- The force-record `sources` entry in `ijc.story.tome-that-would-not-bend` (see rulings).
- Every date item in the rulings above.

## For the build thread: same fault elsewhere

- `ijc.quote.julius-custom` body: "The primacy claim's earliest surviving voice within this world's own window". Body text of a quote record, not spoken; archivist wording only. The ranking is already limited to the window, so it agrees with the corrected story.
- `ijc.source.chrysostom-eutropius` body line 65: "Eutropius left the church, was taken, and was exiled to Cyprus". Not spoken. It rests only on the 1889 editor's introduction (npnf109 lines 17569-17570). If a spoken record ever draws on it, the same hold applies.

## What was searched

- Diffs `git diff 09aa8fc1 2b2fa4e6` for all seven changed records; each record read whole in the working tree; the eight notes files.
- Optatus (`optatus_against-the-donatists.txt`) Appendix X, lines 7190-7225.
- Ambrose Ep. LI (npnf210 lines 44070-44082) and the description of De obitu Theodosii (lines 1340-1352; the oration's text is not in the file).
- Theodoret V.17 (npnf203 lines 16499-16565); grep of npnf203 for "circus" and "hippodrome" (hits only at lines 9887, 9896, 12801, none on Thessalonica).
- Sozomen VII.25 (npnf202 lines 42146-42200), VII.4 (40566-40640), III.8 (31225-31300), VIII.7 (43098-43142); Socrates VI.5 (17312-17368), VI.1 (line 16989), II.37 (8555-8590), II.40 (9318-9330), II.41 (9520-9570); grep for "great church", "anomoion", "homoiousion".
- Paulinus, Life of Ambrose 24 (lines 4224-4372, Latin and English); grep for "penance" and "Thessalonica".
- Chrysostom, Homilies on Eutropius (npnf109 lines 17560-17575, 17730-17745, 17800-17818, 17860-18100; grep for "exile", "Cyprus", "ancient").
- Augustine, Confessions IX.7 (npnf101 lines 13741-13823 chapter bounds; text 13760-13780).
- Eusebius HE V.24 (npnf201 lines 31300-31675).
- Lactantius ch. XXIV (anf07 line 10337), XLIV (10612-10645, "Milvian bridge", "fled towards the broken bridge"), XLVIII (10674-10702).
- Athanasius, Apol. c. Ar. 21-22 (npnf204 lines 22890-23000).
- Chalcedon extracts, npnf214 lines 22505-22540.
- Scope lines (`work:`, "ONLY", "only") of all 30 ijc source records; license values of every ijc entry for the four sources newly cited.
- `records/ijc` grep for "hunting", "built in stone", "circus", "countermand", "revok", "exiled", "ancient right", "earliest surviving", "earliest voice", "established church", Damasus with "stone", "inscri", "tomb", "epigram", "secretary"; and every record naming Eutropius.
- `records/worlds/ijc.yaml` time window.
- Not checked: whether the recorded audio files match the new tellings (outside the repo text).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
