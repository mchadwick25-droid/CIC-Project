# alx full-read fix pass: independent review, round 1, part 2 (force records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.

VERDICT: REVISE (3 blocking, 4 non-blocking; 0 dates to restore)

## Records reviewed

| Record | Sentences changed or added | Result |
|---|---|---|
| alx.force.apostolic-tradition | description: 6 new sentences; manifestation 2 | REVISE (finding 1, finding 4) |
| alx.force.arian-controversy | description: sentence 1, sentences 5 and 6; manifestation 2 | PASS |
| alx.force.chalcedonian-fracture | description rewritten into 5 sentences; first sentence held | PASS WITH NON-BLOCKING (finding 6) |
| alx.force.gnostic-challenge | description: sentences 5, 9, 11; manifestation 1 | REVISE (finding 2, finding 5) |
| alx.force.origen-demetrius-conflict | description: 3 new sentences; both manifestations | REVISE (finding 3) |
| alx.force.platonic-environment | description: paragraph 1 sentences 1 to 5, paragraph 2; manifestation 2 | PASS WITH NON-BLOCKING (finding 7) |
| alx.force.scripture-ongoing | manifestation 2 | PASS |
| alx.force.teacher-bishop-ongoing | description: sentences 4 and 5 | PASS WITH NON-BLOCKING (finding 6b, listed as finding 6 part b) |

All eight files parse as YAML. Every body is empty. No confidence field changed in the diff. The force records carry no `use_note` block, so the `use_note.status` check does not apply. No record-talk word ("source(s)" not followed by "of", "record(s)", "survives", "reach us", "evidence", "attested", "documented", "preserved", "modern") appears in any `description` or `manifestations` line. None of the seven trimmed reading cards is in this set. The one quoted YAML list item is arian-controversy manifestation 2; it parses and its meaning matches the notes.

## Findings

### 1. BLOCKING. alx.force.apostolic-tradition, `description`, last two sentences

Record words: "A person can be a believer without learning. So the washing, the bread and the shared life form people before any school, and apart from one."

Source: Clement, Stromata I.6, `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, lines 28078-28083: "But as we say that a man can be a believer without learning, so also we assert that it is impossible for a man without learning to comprehend the things which are declared in the faith." The chapter title is "The Benefit of Culture" (notes); lines 28088-28091 go on: "with more ease and more speed will one attain to virtue through previous training ... it is attainable only when they have learned".

Why: The rewrite adds a causal link ("So") that no passage makes. Clement's sentence says nothing about washing, bread or shared life forming people. It also uses the first half of a sentence whose second half, and whose chapter, argue for learning. The voice would be leaning Clement toward a point he makes against. This is a fixer-added link, the class the pass was meant to remove.

Minimal fix: "A person can be a believer without learning, our teacher says. Yet learning helps one grasp what the faith declares. Origen says the great multitude of believers are changed through a simple faith. The washing and the bread were for all the people, not only for the school." (Origen, Contra Celsum I.9, anf04 lines 36361-36373: "the great multitude of believers ... which they have obtained through a simple faith"; Stromata I.1, anf02 lines 27353-27356: "each one of the people individually should take his part".)

### 2. BLOCKING. alx.force.gnostic-challenge, `description`, sentence 9

Record words: "They set themselves against the Maker, and some ran down the body."

Sources: Stromata IV.26, anf02 lines 40512-40513: "Those, then, who run down created existence and vilify the body are wrong". The passage names no school. The chapter heading at line 40510 is "How the Perfect Man Treats the Body and the Things of the World." Stromata IV.13, lines 39095-39098, says of Valentinus alone: "he also, similarly with Basilides, supposes a class saved by nature ... and that the origin of death is the work of the Creator of the world"; lines 39124-39125, "these, the rivals of the Creator", speaks of Valentinus's "peculiar race".

Why: "They" is the Valentinian and Basilidean movements together. The only "rivals of the Creator" text names Valentinus's followers, not Basilides. "Some ran down the body" pins an unnamed passage on these movements. I searched the anf02 file for "Marcion", "Valentin" and "Basilid" near "body", "flesh", "matter" and "creation". The only link is in Stromata Book III (lines 36915-36916, "Marcioni, et Valentino quoque est corpus animale"), which is Latin only and which the record's own Stromateis locus excludes. So the attribution is unsupported.

Minimal fix: "Valentinus made death the work of the world's Maker. Our teacher said that those who run down the body are wrong."

### 3. BLOCKING. alx.force.origen-demetrius-conflict, `description`, last sentence

Record words: "The break itself is clear. Its details rest on Eusebius."

Source: Jerome, De viris illustribus 54, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 40535-40538: "having been ordained presbyter by Theoctistus and Alexander, bishops of Cæsarea and Jerusalem, he offended Demetrius, who was so wildly enraged at him that he wrote everywhere to injure his reputation." The fixer added this very locus to the record's `sources` (alx.source.jerome-de-viris, a source record in this world).

Why: A false limit. A vendored text with a source record in this world gives details of the break (the two bishops by name, Demetrius writing everywhere) that do not come from Eusebius. The fixer read the sentence and left it while adding the Jerome locus that contradicts it.

Minimal fix: "The break itself is clear. Its details come from later tellers, Eusebius and Jerome."

### 4. NON-BLOCKING. alx.force.apostolic-tradition, `manifestations` line 2

Record words: "the whole church's shared life, which reaches the many who cannot give time to study"

Source: Contra Celsum I.9, anf04 lines 36355-36358: "partly on account of the necessities of life, partly on account of the weakness of men, as only a very few individuals devote themselves earnestly to study".

Why: Origen gives two reasons, needs of life and human weakness. "Cannot give time" keeps only the first. Not wrong, but narrower than the text.

Minimal fix: "the whole church's shared life, which reaches the many who do not give themselves to study"

### 5. NON-BLOCKING. alx.force.gnostic-challenge, `manifestations` line 1

Record words: "not a gift of nature to a race saved by birth"

Source: Stromata II.3, anf02 lines 32107-32109: "knowledge springs up in their own selves (who are saved by nature)"; IV.13, lines 39095-39096: "a class saved by nature, and that this different race has come hither to us from above".

Why: The text says "by nature" and "from above", not "by birth". The gloss is mild but adds a word the passage does not use.

Minimal fix: "not a gift of nature to a race saved by nature" or, plainer, "not a gift to a class saved by nature".

### 6. NON-BLOCKING. Two wording points

a. alx.force.chalcedonian-fracture, `description`. With the first sentence held, the spoken text no longer says what the fracture was; "This fracture" leans on the `name` alone. The pattern sentence, "once a contest over the confession begins, it does not simply resolve", is a universal drawn from one case. Ad Afros 2, `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 60556-60563, gives the case: "already the men we refer to have held ten or more synods ... so far they have gained nothing ... But the word of the Lord which came through the ecumenical Synod at Nicæa, abides for ever". Athanasius tells it as a contest that went on, not as a rule about all contests. Minimal fix for the pattern sentence: "In our day the contest over the confession went on after Nicaea, synod after synod."

b. alx.force.teacher-bishop-ongoing, `description`, sentence 4: "They met in calmer years too, not only in the sharp quarrel." "They" is the two tensions, yet the next sentence (Eusebius VI.3.8, npnf201 lines 32796-32798; VI.8.3, lines 33210-33214) shows bishop and teacher working together, not a tension. The pairing reads unclearly. Minimal fix: "Bishop and teacher also worked together in calmer years, not only in the sharp quarrel."

### 7. NON-BLOCKING. alx.force.platonic-environment, `description`, paragraph 2

Record words: "Porphyry met Origen when he was young"

Source: Eusebius VI.19.5, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 34984-34985: "a man whom I met when I was young"; line 34965: "Origen, whom he says he knew in his youth".

Why: "he" can be read as Origen. It was Porphyry who was young.

Minimal fix: "Porphyry met Origen when Porphyry was young, and he later wrote books against us."

## Checked and found sound (changed sentences)

- apostolic-tradition: "The community received the teaching of the church as handed down in order from the apostles." De Principiis Preface 2, anf04 lines 22435-22437: "the teaching of the Church, transmitted in orderly succession from the apostles". Supported. "The church received from the apostles the baptism of little children too." Commentary on Romans V.9, Latin file lines 24222-24223: "ecclesia ab Apostolis traditionem suscepit, etiam. parvulis baptismum dare". Supported, as Rufinus's Latin gives it. "Scripture was read aloud and explained, to lead people to God." Contra Celsum III.50, anf04 lines 44815-44817: "by means of readings, and explanations of the things read, we lead men to the worship of the God of the universe". Supported. "With them came the washing that made new, the shared bread, and the teaching of those coming in." Paedagogus I.6 line 19292; Stromata I.1 lines 27353-27356; Contra Celsum III.51 lines 44840-44847. Fair.
- arian-controversy: sentence 1 against Contra Arianos II.19, npnf204 lines 46728-46732 ("He is a creature, but not as one of the creatures"); the words are the Arians' answer to Alexander, and the editor's endnote ties them to Arius's letter. Fair. "Our bishop says the faith had passed down from father to father." De Decretis 27, lines 28701-28702: "this view has been transmitted from father to father". Fair. "Now the bishops had to gather the sense of Scripture and say it more plainly" against De Decretis 20, lines 28015-28018: "compelled on their part to collect the sense of the Scriptures, and to re-say and re-write what they had said before, more distinctly still". Supported. Manifestation 2 against II.67 (lines 49589-49591) and II.69 (lines 49673-49675). Supported.
- origen-demetrius-conflict: "He left the school in Heraclas's charge." Eusebius VI.26, lines 36331-36334: "Origen removed from Alexandria to Cæsarea, leaving the charge of the catechetical school in that city to Heraclas". Supported. "Origen's long teaching in Alexandria came to an end." Jerome 54, lines 40530-40532 ("he flourished many years"). Fair. Both manifestations fair.
- platonic-environment: paragraph 1 against Eusebius VI.19.6 and 8 (lines 34990 and 35050: "a hearer of Ammonius"; "continually studying Plato, and he busied himself with the writings of Numenius") and Contra Celsum VII.42 (anf04 lines 59333-59347). Fair; "careful steps" is a fair plain rendering of "synthesis ... analysis ... analogy". "Later tellers speak of teachers who explained Plato and Plotinus together." Socrates II.35 line 8376 and VII.15 lines 19550-19551. Fair, voiced as later tellers.
- scripture-ongoing: manifestation 2 against Contra Celsum III.50 (lines 44815-44817) with III.51 (lines 44851-44852, "their public assembly"). Fair.
- teacher-bishop-ongoing: sentence 5 against Eusebius VI.3.8 and VI.8.3 as quoted above; rightly voiced as later tellers. Supported.

## Held claims checked

- chalcedonian-fracture, held first sentence. I listed every vendored file that a source record in `records/alx/source/` names. npnf214 is named, but only by alx.source.nicene-creed-325 (creed at lines 2408-2429) and alx.source.alexandrian-canonical-answers (Dionysius, Timothy, Theophilus). Neither covers the acts of Chalcedon. Removal warranted under the rules. See "For the project lead".
- platonic-environment, "Albinus". I grepped the fourteen vendored files named by alx source records. Hits are a Roman procurator (npnf203 line 39310), "Clodius Albinus" (anf04 line 876), "Balbinus" (anf06 line 28279) and the like. No Platonist Albinus. Removal warranted.
- platonic-environment, "That became the school's ongoing rival." No vendored text calls Plotinus's school the school's rival. The kept form (Porphyry "wrote books against us", npnf201 line 34960) is right. Removal warranted.
- platonic-environment, "Saccas". In npnf201 VI.19 the name appears only in the editor's endnote (lines 34991-34992: "Of the life of Ammonius Saccas, the 'father of Neo-Platonism'"). Porphyry's words give "Ammonius" only. Removal warranted.

## Consistency

- platonic-environment now agrees with alx.force.neoplatonic-challenge ("He slandered Origen, whom he had met in his youth"; "a hearer of the philosopher Ammonius and was always studying Plato").
- apostolic-tradition ("A person can be a believer without learning") and gnostic-challenge manifestation 1 ("knowledge joined to faith and reached by learning") agree with each other and with Stromata I.6.
- "Our bishop" names Athanasius in arian-controversy and Demetrius in teacher-bishop-ongoing. Each is clear in its own sentence. No finding.
- scripture-ongoing keeps "Scripture was the primary formative instrument." apostolic-tradition (after the fix in finding 1) speaks of washing and bread for all. The two do not contradict, since Festal Letter 39.6 (npnf204 lines 68808-68809, "In these alone is proclaimed the doctrine of godliness") grounds Scripture's place in teaching, not over the sacraments.
- Same event told two ways: origen-demetrius-conflict says Origen "left" and "was gone"; teacher-bishop-ongoing says "the sharp quarrel". Consistent.

## Dates to restore

None. The diff removes or changes no AD year or span in these eight records. "Nicaea (325)", "c. 318-381", "c. 400", "451", "c. 231-234", "c. 230s" and "c. 150-300" all stand as before.

## Rulings on the fixers' unsettled items

- apostolic-tradition, Commentary on Romans as Rufinus's Latin voiced as the church's word: the spoken sentence "The church received from the apostles the baptism of little children too" is supported by the Latin at lines 24222-24223. Supported. Whether Rufinus's Latin may be voiced plainly is a policy point; see "For the project lead".
- apostolic-tradition, `retrieve_when` mismatch: not a spoken sentence. To the project lead.
- arian-controversy, "Nicaea (325)" and "decades of Nicene defense": stay under the dates rule. "Decades" is fair on Ad Afros 2 (ten or more synods since Nicaea) and Apologia contra Arianos 87.
- arian-controversy, `name` "highest formation impact": a ranking no passage gives. Name field; to the project lead.
- arian-controversy, De Decretis locus "whole work": not spoken. No ruling needed.
- chalcedonian-fracture, possible new source record for the Chalcedon acts: to the project lead.
- chalcedonian-fracture, "c. 400" and "451": stay under the dates rule.
- chalcedonian-fracture, vague Contra Arianos locus: not spoken. No ruling needed.
- gnostic-challenge, "c. 150-300" in `name`: stays under the dates rule.
- gnostic-challenge, loose De Principiis Preface locus: not spoken. No ruling needed.
- origen-demetrius-conflict, "c. 231-234": stays under the dates rule. The edition's endnote (npnf201 line 36332, "The tenth year of Alexander Severus, 231 a.d.") is the editor's dating, as the fixer says.
- origen-demetrius-conflict, Rufinus's Apology (Demetrius's condemnation): to the project lead.
- platonic-environment, "Middle Platonist" in `name`: a later scholars' category in a name field. To the project lead.
- platonic-environment, relation to neoplatonic-challenge: not spoken. To the project lead.
- scripture-ongoing, "anthology" for the Philocalia: fair. The fixer's premise is wrong, though. The record alx.source.origen-philocalia (line 18) says the anthology was "compiled in-horizon by Basil the Great and Gregory Nazianzen" (line 47: "c. 358-378"). So the word needs no defense as a post-horizon description. Leave the manifestation as it is.
- teacher-bishop-ongoing: none.

## Second read of unchanged records

The unchanged list for this set (`alx_R2_unchanged.txt`) is empty. No second read was possible.

## For the project lead

- Chalcedon: should a source record be built for the Chalcedon acts in `cic/texts/npnf214_seven-ecumenical-councils.xml` (Session V, lines 20166-20178; Canon XXX, lines 22516-22525, per the fixer)? Without it the chalcedonian-fracture description cannot say what the fracture was.
- Name fields carry claims no passage gives and that the fixers may not touch: "highest formation impact" (arian-controversy), "Middle Platonist" (platonic-environment), and the dates in five names.
- Force records carry no `use_note` block, so changed forces cannot be marked provisional. Decide whether forces need one.
- Rufinus's Latin (Commentary on Romans) voiced as plain church word, as in alx.dw.original-sin and now apostolic-tradition.
- Rufinus's Apology as a possible source record for Demetrius's condemnation of Origen.

## For the build thread: same fault elsewhere

- "highest creature" (the ranking removed from arian-controversy): `records/alx/doctrinal_witness/alx.dw.was-jesus-god.md` line 64, "taught that the Son was the first and highest creature"; `records/alx/term/alx.term.homoousios.md` lines 48-49, "fully God, not the highest creature". Contra Arianos II.19 (npnf204 lines 46730-46731) gives "a creature, but not as one of the creatures".
- "knowledge for all, not an elite" (the claim gnostic-challenge's fixer found contradicted by Stromata V.3, anf02 line 41341, "'Knowledge is not in all'"): `records/alx/voice_craft/alx.voice.craft.md` line 29.
- "non-literate majority" (narrowed in apostolic-tradition): `records/alx/gravity/alx.gravity.scripture-formative.md` line 71 and `records/alx/contested_claim/alx.contested.ecology-wide-primacy.md` line 48. Both appear in framing that names the claim as unproven, so they may be right where they stand; check them against Contra Celsum I.9.

## What was searched

- `git diff` base to HEAD for each of the eight records; each record read whole in the working tree; each notes file read.
- Every passage the notes and new loci give, read at the stated lines: anf02 (Stromata I.1, I.6, II.3, IV.13, IV.26, V.1, V.3; Paedagogus I.6), anf04 (Contra Celsum I.9, III.50, III.51, VII.42; De Principiis Preface 2, IV.1.26), the Origen Romans Latin file, the Philocalia file (lines 79, 81), npnf201 (Eusebius VI.3.8, VI.8.3-5, VI.19.2-8, VI.26), npnf202 (Socrates I.5, II.35, VII.15), npnf203 (Jerome 54), npnf204 (Contra Arianos II.19, II.67, II.69; De Decretis 20, 27; Ad Afros 2; Festal Letter 39.6).
- The list of vendored files named by `records/alx/source/*.md` (fourteen files), and greps across them for "Albinus", "Chalcedon", "Coptic" and "rival"; the two npnf214 source records read to see what they cover.
- anf02 greps for Marcion, Valentinus and Basilides with body, flesh, matter or creation.
- Greps across `records/alx` for "Saccas", "highest creature", "Albinus", "most fruitful", "non-literate" and "knowledge for all".
- YAML parse, body length, confidence fields and record-talk words checked by script over the eight files.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
