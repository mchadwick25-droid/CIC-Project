# alx record fixes for OG-47 (2026-12-16)

Drafted by Sonnet. Not yet reviewed by Opus. Source of the fault list: `Build/worlds/alx/Open_Gaps_Tracking.md`, OG-47. Evidence: `Build/Ministry/Features/V7-Controlled-Test/Decision_Report.md`, "Faults in the records", and the reads under `Reads/`.

Paths: ANF = `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` (anf02), `anf04_tertullian4-minucius-felix-commodian-origen1-2.xml` (anf04), `anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml` (anf06), `anf09_gospel-of-peter-diatessaron-origen-commentaries.xml` (anf09); NPNF = `npnf201_eusebius-church-history-life-of-constantine.xml` (npnf201), `npnf202_socrates-sozomen-ecclesiastical-histories.xml` (npnf202), `npnf204_athanasius-select-works-letters.xml` (npnf204), all under `cic/texts/`. Line numbers are file lines.

## Changes made

| fault (as logged) | record id | field | before (short) | after (short) | source passage opened |
|---|---|---|---|---|---|
| Clement bee card says "names teachers" and "names no one" | alx.quote.clement-bee | reading_card.source_says | "He names teachers from Greece to the East." | "He gives his teachers' lands, not their names - Greece, Magna Graecia, Syria, Egypt and the East." | anf02 Stromateis I.1, lines 27483-27492 (Ionic in Greece, Magna Graecia, Coele-Syria, Egypt, the East; "the last ... concealed in Egypt") |
| Clement schoolmaster card softens "necessary to the Greeks for righteousness" and states "God gave it" without "Perchance" | alx.quote.clement-schoolmaster | reading_card.source_says | "philosophy helped the Greeks toward righteousness ... God gave it, as he gave the law." | "philosophy was necessary to the Greeks for righteousness ... God caused it by consequence ... 'Perchance' it was given to the Greeks directly, a schoolmaster toward Christ" | anf02 Stromateis I.5, lines 27882 ("philosophy was necessary to the Greeks for righteousness"), 27889-27895 ("of others by consequence, as philosophy. Perchance, too, philosophy was given to the Greeks directly") |
| Cards cite the project's own construction documents and rate Widely Accepted (Clement card) | alx.quote.clement-schoolmaster | reading_card.historians_conclude (text, confidence) and sources.historians_conclude | "The construction record names Clement as setting the faith-and-philosophy template, citing van den Hoek (1988)." Widely Accepted | Clement's own words (philosophy a preparation, as the law was for the Hebrews) plus the ANF editor's reading of "justified" (no justification apart from Christ). Documented | anf02 lines 27890-27895; anf02 editor's Elucidation VI, lines 31722-31738; editor's note at line 27873 |
| Leonides card: rated Contested, says Eusebius praises the boy's zeal; record rates Widely Accepted and says zeal is not admired | alx.story.leonides-martyrdom | reading_card.open | "Eusebius praises the boy's zeal and credits Providence for stopping him." | "Eusebius credits Providence with stopping the boy, through his mother, and calls his letter the first sign of his wisdom." | npnf201 HE VI.2.3-6, lines 32520-32565 (Providence "prevented his desire through the agency of his mother"; "his zeal beyond his age"; the letter is "the first evidence of Origen's youthful wisdom and of his genuine love for piety") |
| same | alx.story.leonides-martyrdom | reading_card.historians_conclude (text, confidence) and sources.historians_conclude | "The persecutions are documented, but Leonides's particulars rest on Eusebius alone ..." Contested; cited Doc_09 and Doc_08 | Martyrdom in the tenth year of Severus, 201-202, and the Chronicle gives the same year; household details rest on Eusebius alone. Widely Accepted (now matches the record) | npnf201 editor's note to HE VI.1, lines 32433-32459 ("the tenth year of Severus (201-202 a.d.), which is stated also by the Chron.") |
| methexis plain meaning says "Not by becoming God"; the cited Athanasius line says "that we might be made God" | alx.term.methexis | plain_meaning; use_note.means; senses.evidential (quotes) | "Not by becoming God - by becoming fully what a creature was made to be" / "not by becoming God but by becoming fully a creature" | "by grace and not by nature. Athanasius wrote that the Logos became man that we might be made God. The Son has God's life by nature; we share it by grace." / "by grace and not by nature, because the Logos entered human nature" | npnf204 De Incarnatione 54, line 18743-18744 ("For He was made man that we might be made God"); Contra Arianos I.37-38, lines 43542-43600 (sons "by nature" against sons by grace, "received the Spirit by participation") |
| Cards cite construction/lexicon documents and rate Widely Accepted (De Incarnatione card) | alx.quote.athanasius-made-god | reading_card.historians_conclude (text, confidence), whose_view, sources.historians_conclude and whose_view | "The construction record reads theosis as formation's horizon, held by Clement, Origen and Athanasius." Widely Accepted; cited Doc_04 | Robertson's endnote 347 (2 Peter 1:4; Irenaeus; Origen "touches the same thought", Athanasius closer to Irenaeus) and Clement's Exhortation, "how man may become God". Documented | npnf204 lines 18744-18758; anf02 line 15351 (Protrepticus I) |
| De Incarnatione date "318" not marked as disputed (to check) | alx.quote.athanasius-made-god; alx.quote.athanasius-death-trampled-down | reading_card.setting | "usually dated in or shortly before 318" | "Its editor dates it in or shortly before 318 and says the exact year is uncertain." | npnf204 lines 12082-12092 (editor: "How long before the limit thus fixed the work was composed it is impossible to say with certainty ... the date usually adopted, viz. in or shortly before 318") . Checked: the fault is partly real (the card hedged with "usually" but did not say the editor calls it uncertain); not disputed between scholars in the Library |
| same card pattern (De Incarnatione card) | alx.quote.athanasius-death-trampled-down | reading_card.historians_conclude (text, confidence), sources.historians_conclude | "The construction lexicon holds resurrection as reversal, not resuscitation, with the body sharing in it." Widely Accepted; cited a Lexicon chunk | "Athanasius argues from what can be seen. Death is now scorned, so Christ has beaten it. He ties this victory to the Cross and to the resurrection of Christ's body." Documented | npnf204 On the Incarnation 29, lines 17442-17450 |
| Gregory Address card cites construction documents and rates Widely Accepted | alx.story.gregory-formation | reading_card.historians_conclude (text, confidence), sources.historians_conclude | "The construction record reads the Address as first-person testimony whose praise idealizes but does not invent." Widely Accepted; cited Doc_09 and Doc_02 | "The Address is a pupil's farewell speech of praise. The ANF editors call it full of faults, with some praise near flattery, yet sincere and grateful." Contested (matches the source record: authorship and date are disputed) | anf06 editor's introduction, lines 763-772 ("abounds with faults"; "evident sincerity and heartfelt gratitude"); anf06 editor's note, lines 4284-4292 ("puerile or bordering on flattery"; "there is nothing in it unreal") |
| alx.dw.suffering years 203-260, while its Eusebius VII.22 letter is dated c. 263 | alx.dw.suffering | use_note.years | {from: 203, to: 260} | {from: 203, to: 263} | npnf201 HE VII.22 editor's note, lines 41020-41036 ("written shortly before Easter of the year 263"); also line 41132 |
| alx.force.apostolic-tradition cites the Paedagogus for teaching before baptism; katechesis says that book addresses the baptized | alx.force.apostolic-tradition | sources; manifestations[0] | source: clement-paidagogos "I (catechetical formation as received practice)"; "the catechumenate as received structure (Paedagogus)" | sources: Stromateis I.1 (tradition from the apostles), Paedagogus I.6 (for baptism, addressed to the baptized), Contra Celsum III.51 (for the staged catechumenate); manifestation: "the catechumenate as a staged, tested path (Origen, Contra Celsum III.51)" | anf02 lines 27497-27502 and 19292; anf04 lines 44838-44852 |
| alx.term.baptism: a `not_for` entry argues against Clement's own point in Paedagogus I.6 | alx.term.baptism | use_note.not_for | "saying the baptized come up from the water already fully formed" | entry removed | anf02 Paedagogus I.6, lines 19292-19305 ("being baptized, we are illuminated ... being made perfect"; "Now we call that perfect which wants nothing"; "We then alone ... are already perfect") |
| alx.dw.church-failure claims exile and condemnation after Nicaea beyond sources that end before it | alx.dw.church-failure | text; positions[2]; sources | "After Nicaea, the church itself learned to use exile and condemnation, and our own sources tell it as the church's own act." Sources only Dionysius and Eusebius HE | The council condemned Arius; the emperor sent Arius and his friends into exile; later the emperor exiled Athanasius after rival bishops accused him. Added source Socrates I.8 and I.35 | npnf202 Socrates HE I.8, lines 2962-2968 ("the Synod anathematized Arius ... an edict of the emperor sent Arius himself into exile"); I.35, lines 5360-5370 ("the emperor ... condemned him to exile") |
| alx.dw.church-failure cites Book VII for the lapsed, where the deathbed story is VI.44 | alx.dw.church-failure | sources[1].locus | "VI.8 (the rupture), VII (the lapsed controversy)" | "VI.8 (the rupture); VI.41-45 (the lapsed under Decius, Serapion absolved at the point of death at VI.44, Dionysius to Novatus at VI.45)" | npnf201 lines 37758-37920 (VI.41, many "came forward immediately" to sacrifice), 38823-38870 (VI.44 Serapion), 38897-38930 (VI.45) |
| (same record, rule 5) "our own record shows", "our own sources tell it" | alx.dw.church-failure | text | "Here is what our own record shows" | "We do not hide them, and we leave the wounds in view." | n/a (wording) |
| Arsinoite card: "settled by patient argument" where the editor's note says chiliasm persisted | alx.story.arsinoite-conference | reading_card.contributes; historians_conclude (text, sources) | "disputed belief settled by patient argument, not decree" / construction record citation | "met by patient argument, not decree, though the argument did not end the belief everywhere"; historians_conclude now the ANF editor's notes | npnf201 editor's note to HE VII.24, lines 41230-41260 ("chiliasm still prevailed in some of the outlying districts of Egypt for a number of generations"; "a decided victory for Dionysius"), 41292-41296 (Nepos's book "directed against Origen and other allegorical interpreters") |
| Demetrius loci: words about Origen's self-castration applied to his ordination | alx.dw.councils | sources[1].locus; use_note.not_for[3] | locus quoted "wrote of his deed as most foolish" and "accused him bitterly" as being "over the ordination"; not_for: "what he condemned was Origen's ordination" | locus states that Demetrius wrote of the boyhood deed as most foolish, and accused Origen bitterly after the Palestinian bishops ordained him, with those bishops; McGiffert for the synod's grounds (irregular ordination and alleged heterodoxy); not_for now says Eusebius gives his ground as "the boyhood deed and ordination" | npnf201 HE VI.8.1-5, lines 33200-33233; McGiffert Note, lines 51969-52090 |
| Clement's "presbyterate" passage on the perfected believer read as church office | alx.term.episkopos | senses.personal; body note | "Clement said of presbyters ... The office came after a good life." | Clement speaks of the perfected believer, who is "in truth a presbyter of the Church ... not as being ordained by men"; "He was not telling how the church chose its presbyters." Body note says the same | anf02 Stromateis VI.13, lines 47853-47866 ("Those, then, also now, who have exercised themselves ... Such an one is in reality a presbyter of the Church") |
| same (card side) | alx.quote.the-grades-here-in-the-church | reading_card.source_says; contributes; historians_conclude (text, confidence, sources) | "One is enrolled as presbyter because righteous, not righteous because presbyter." / "offices as steps of advance in holiness" / construction record, Widely Accepted | Clement says the perfected believer is in truth a presbyter; the grades copy a heavenly order; Clement calls it his own opinion. Documented | anf02 lines 47853-47866, 47889-47890 |
| alx.dw.god sun image against De Principiis I.1 (to check) | alx.dw.god | text; sources[0].locus | "God is known the way light is known. You do not stare at the sun; you see everything else by it." | "We know God as we know the sun. Our eyes cannot look at the sun itself, but its rays show how great it is. The works of providence are rays of God's own nature." | anf04 De Principiis I.1.6, lines 22789-22799 ("Our eyes frequently cannot look upon the nature of the light itself ... the works of Divine Providence ... are a sort of rays"); I.1.1, lines 22666-22671 (God is not light as the sun is). Fault confirmed: the old line said you "see everything else by" God, which Origen does not say |
| alx.term.oikos contradicts itself (to check) | alx.term.oikos | senses.informational | "sometimes fifteen to forty people ... For most believers, this was where formation actually happened, far more than the school or even the weekly Eucharist." | "...dependents. Clement spoke to its head as responsible for how the household lived. We did not write down how far that reached ordinary believers." | anf02 Paedagogus II-III (household passages, lines 21313, 21794, 22171, 25104-25110, 25285-25309); no passage gives "fifteen to forty" or ranks the household above the school or Eucharist. Fault confirmed: the line claimed a reach that the record's own translational sense and not_for say is unknown |
| alx.dw.jesus text conflicts with its own not_for (to check) | alx.dw.jesus | text; sources[2].locus | "To us Jesus is the Logos ... for the people who followed him it meant nothing less than a shared life" | "Our teachers held that Jesus is the Logos ..." plus "They did not all speak of the Word in one way. Origen called the Father the only true God, and said the Son is God by sharing in the Father's divinity." and "And, our teachers said, it meant ... opened to those who followed him." | anf09 Origen on John II, lines 22518-22545 ("the only true God"; "all beyond the Very God is made God by participation in His divinity"); npnf214 Creed of Nicaea, lines 2405-2420 (anathema on "there was a time when the Son of God was not"), read for the clarification the record's tension names |
| alx.term.logos against its scope (to check) | alx.term.logos | senses.informational | "the center this world's whole faith turns on" | "the center of the teachers' faith" | the dw.jesus not_for ("the whole community's faith, when the surviving sources are intellectual") and the adjudicator reads at `Reads/replies/adjudicator/i3fd486a7f2e8.json`; Origen/Clement sources are all teachers' texts |
| alx.dw.was-jesus-god rests triadic baptism "from the beginning" on Ad Afros alone (to check) | alx.dw.was-jesus-god | sources (new row; Ad Afros row clarified) | one baptismal-formula source: Ad Afros 11 (c. 369) | added Origen De Principiis Preface 4 and I.3.2; Ad Afros row says it shows the formula in Athanasius's own time only | anf04 lines 22481-22483 ("the apostles related that the Holy Spirit was associated in honour and dignity with the Father and the Son") and 23563-23567 ("saving baptism was not complete except by ... the naming of Father, Son, and Holy Spirit"); npnf204 line 60954 |

## Checked, no fault

- alx.demo.marriage-ending, "wrong cause for Stromateis III being unquotable": the current text no longer gives a cause. The horizon sweep cut the line "come down in a form we cannot quote to you in your tongue" (`Build/Ministry/Features/Horizon-Guard/sweep/alx.md`, row for alx.demo.marriage-ending). The cause stated in `alx.limit.marriage` (`why_sources_cannot_answer`: "ANF left it in Latin") matches the file: anf02 line 35140-35142, "the Editors have deemed it best to give the whole of this book in Latin". No edit.
- alx.term.theosis, "claims a verbatim check whose passage did not resolve": the passage resolves. "For He was made man that we might be made God" stands at npnf204 line 18743-18744, and the quoted words in the record match it. The reader held a trimmed passage. No edit.
- alx.quote.demetrius-accused-him-bitterly (Demetrius loci): the quote, the card and the use note all keep the boyhood deed and the ordination apart ("seeing that he was prospering ... wrote of his deed as most foolish"; "accused him bitterly" after the ordination). No fault found there; the logged fault sat in alx.dw.councils (fixed above).
- alx.term.katechesis: already says the Paedagogus addresses the baptized (anf02 line 19292); it is correct. The fault was in alx.force.apostolic-tradition (fixed above).
- De Incarnatione "318" (alx.source.athanasius-de-incarnatione): the source record already carries the editor's caution in `divergence_note` (npnf204 lines 12082-12092). Only the two cards needed the fix above.

## Not fixable from the Library

- alx.limit.marriage `why_sources_cannot_answer` says "the modern translations are in copyright". Nothing in `cic/texts/` supports or refutes this, and the record was not changed. It is not a logged fault.
- The Gregory card's `open` line, "Nautin disputed its authorship and date", and the source record's `divergence_note` rest on a modern scholar that is not vendored (no "Nautin" in anf06). I did not touch them. The card's new rating, Contested, follows the source record's own rating, not an opened passage.
- alx.story.leonides-martyrdom: "Chronicle" in the editor's note is Eusebius's own Chronicle; the Chronicle itself is not vendored, so the second witness for the year 202 is the editor's word.

## Needs Opus rendering

None. No `modern_rendering` was written or changed. Quote records touched (alx.quote.clement-bee, clement-schoolmaster, athanasius-made-god, athanasius-death-trampled-down, the-grades-here-in-the-church) had only their reading cards edited.

## Left as found (outside OG-47, seen while working)

- 23 other cards still cite the construction record or lexicon and rate Widely Accepted (the 24 grep hits minus alx.quote.the-grades-here-in-the-church, which was re-grounded here): alx.story.plague-nursing, origen-daring-deed, potamiaena, origen-demetrius, didymus-meeting, john-young-robber; alx.quote.clement-new-song, to-believe-or-disbelieve, couches-and-trenchers-and-bowls, clement-rash-martyrdom, timothy-ordinary-questions, appointed-by-the-fathers-to-be-read, clement-instructor, a-doctrine-they-would-not-have-taught, dionysius-nepos, origen-punishment-heals, dionysius-plague, no-sun-no-moon-no-sky, origen-gospel-firstfruits, origen-scripture-senses, clement-possessions, athanasius-fountains, gregory-spark. The same fault, not logged by name in OG-47.
- alx.dw.god still says "(Only after Nicaea was that last part said with full clarity.)" and `years: {from: 180, to: 254}`; alx.term.logos `translational` says "after 325" while its years end at 325. Both speak past the record's own years (horizon, OG-48/OG-51 territory).
- alx.dw.god says the Word and Spirit are "not lesser gods", but Origen on John II (anf09 lines 22541-22545) says all beyond the Very God are God by participation and the Son is of more exalted rank than the other gods. The adjudicator ruled this tier 3. Not changed.
- alx.demo.marriage-ending and alx.demo.woman-authority still speak of "our record" (rule 5 wording).

## Quotes re-verified

Method: every `text` of a quote record, and every quoted phrase of 18 characters or more in every field of the 20 touched records, was run through `engine.m1.quote_verbatim.verify_quote_text` against the vendored anf/npnf XML. Editorial notes are stripped by that function, so phrases inside editors' notes were checked by a whitespace-normalised substring search of the tag-stripped file instead. The engine's own gate also passes (`python -m engine.m10.cli records alx`: PASS).

All quote `text` fields match exactly (whitespace aside):
- alx.quote.clement-bee: anf02 Stromateis I.1, lines 27492-27495.
- alx.quote.clement-schoolmaster: anf02 Stromateis I.5, lines 27890-27895.
- alx.quote.athanasius-made-god: npnf204 De Incarnatione 54, lines 18743-18744 (text ends in "..." by design).
- alx.quote.athanasius-death-trampled-down: npnf204 De Incarnatione 29, lines 17442-17450.
- alx.quote.the-grades-here-in-the-church: anf02 Stromateis VI.13, lines 47889-47900.

Other quoted phrases found in the touched records, all matching: "accused him bitterly" (npnf201 line 33230); "the sons receiving it from the father", "Being baptized, we are illuminated" (anf02 lines 27499, 19292); "how man may become God" (anf02 line 15351); "concealed in Egypt" (anf02 line 27492); "necessary to the Greeks for righteousness", "Philosophy the Handmaid of Theology", "justified by philosophy" (anf02 lines 27882, 27876, 27871); "according to my opinion" (anf02 line 47889); Paedagogus I.6 four-step sentence in alx.term.baptism (anf02 lines 19292-19294); the Stromateis VI.13 "not as being ordained by men ... enrolled in the presbyterate because righteous" passage in alx.term.episkopos (anf02 lines 47856-47867); "Take heed not to change your mind on our account" in alx.story.leonides-martyrdom (npnf201 line 32561); "the truth should be loved and honored most of all", "schisms and apostasies of entire churches", "three successive days" in alx.story.arsinoite-conference (npnf201 lines 41312-41358); "abounds with faults", "evident sincerity and heartfelt gratitude", "puerile or bordering on flattery", "nothing in it unreal" in alx.story.gregory-formation (anf06 lines 767, 771, 4289 and the lines after); "a decided victory for Dionysius" and "the tenth year of Severus (201-202 a.d.), which is stated also by the Chron." (editors' notes, npnf201); "of one substance with the Father" in alx.term.logos (npnf214 line 2412).

Four quote slips were found in touched records and fixed so each now matches exactly:
- alx.quote.clement-bee `sources.historians_conclude`: "Most likely Pantaenus" now reads "Most likely Pantænus" (anf02 line 27489).
- alx.dw.was-jesus-god `sources[4].locus`: the heading quote ended in a comma inside the marks; now "11. Godhead of the Spirit also involved in the Nicene Creed." (npnf204 line 60954).
- alx.dw.was-jesus-god `sources[2].locus`: the Paedagogus I quote used " - " for the source's long dashes; now matches (anf02 line 19255).
- alx.term.methexis `senses.evidential`: the quotes "by participation", "by grace", "by nature" were not all in Contra Arianos I.37-38 as quoted ("by grace" is not there). Now reworded with quotes that are: "from virtue and grace", "received the Spirit by participation", "sons by nature" (npnf204 lines 43560-43575).

Not a quote, left alone: the phrase "sharing in God's life" in alx.term.methexis `retrieve_when` (a topic label, not a citation).

## Gate results

- `python -m engine.m10.cli records alx`: PASS.
- `python -m engine.m10.cli regate alx --base origin/main`: PASS. 5 edited fields read below FK 8 (reported, not failed). The many "not a regression, already failed at the base" notes are existing readability findings on records I did not touch (the facilitator brief, front, arab-conquest and chalcedonian-fracture forces, core). A first run failed two fields of alx.dw.church-failure (text FRE 56.9, positions[2] FRE 48.6); both were rewritten with shorter sentences and now pass.

## Round 2

Drafted by Sonnet, 2026-12-16, against `reviews/alx_V7fix_R1_review.md`. Short names as in round 1. Corrections to round 1: the npnf201 editor is McGiffert (NPNF), not ANF; Eusebius's own Chronicle is not a second witness (not vendored). Line numbers are file lines in `cic/texts/`. No `modern_rendering` or quote `text` was changed.

### Findings and what was done

| # | finding | record and field | what I did | passage opened |
|---|---|---|---|---|
| 1 | 26 cards rest on project documents | the 26 cards below | historians_conclude text, confidence and its `sources` line rewritten from vendored text; "construction record" wording gone | see the 26-card table |
| 2 | councils locus credits McGiffert's ground to Eusebius; guard misreads Eusebius | alx.dw.councils sources[1].locus; use_note.not_for[3]; text | locus now gives Eusebius VI.8.4-5 ("having nothing else ... save this deed of his boyhood, accused him bitterly") and says the doctrinal ground is McGiffert's, from later witnesses (Mansi, Jerome, Rufinus). Guard now forbids saying Eusebius reports a doctrinal charge. Voiced line: "Demetrius accused Origen bitterly after bishops in Palestine ordained him" | npnf201 33217-33233; 51969-52090 |
| 3 | three records disagree on Demetrius's grounds | alx.dw.councils, alx.quote.demetrius-accused-him-bitterly, alx.story.origen-demetrius, alx.force.origen-demetrius-conflict (description) | all four now say the same: Eusebius gives the boyhood deed and ties the break to the ordination; McGiffert, from later writers, adds a charge of false teaching, and thinks the blame for jealousy may be too harsh. The force record said "Demetrius condemned the irregular ordination" (McGiffert's wording); now "turned on Origen and accused him after the Palestinian bishops ordained him". Also "well attested" removed from that line | npnf201 33217-33233; 52014-52060 |
| 4 | church-failure order | alx.dw.church-failure text; positions[2] | "At Nicaea the council condemned Arius, and the emperor sent Arius and his friends into exile." Position now: "Bishops condemned at Nicaea. Later, rival bishops' charges led the emperor to exile our own bishop. The blame was not his alone." | npnf204 2160-2192, 4083-4093 (Robertson's Prolegomena); npnf214 2418-2429 (creed anathemas) |
| 5 | Socrates used past its source record | alx.dw.church-failure sources | Socrates row removed (not widened; I cannot log a decision). Added `alx.source.nicene-creed-325` (anathemas) and new `alx.source.athanasius-apologia-contra-arianos`. Athanasius's exile now rests on Defence against the Arians section 87 ("instead of granting me a hearing, he sent me away into Gaul") and section 9 | npnf204 26114-26130; 22362-22366 |
| 5b | new source record | records/alx/source/alx.source.athanasius-apologia-contra-arianos.md | created, modelled on alx.source.athanasius-ad-afros; rights from the volume's DC.Rights header; loci read directly; the editor's introduction (21587-21618) calls it the most authentic source | npnf204 21583-21618 |
| 6 | was-jesus-god "from the beginning" | alx.dw.was-jesus-god text; positions[0], [2]; use_note.means; sources[3], [4] | voice now says what Origen supports: teachers called Jesus the Logos; Clement and Origen said "God the Word"; Origen said the apostles handed down the Spirit's honor with the Father and the Son, and that baptism was not complete without naming all three. "From the beginning" and "worshiped from the start" cut. Caveat prose removed from both loci | anf04 22481-22483; 23563-23567; anf02 19255 |
| 7 | dw.god "not lesser gods" against dw.jesus | alx.dw.god text; positions[1]; sources | "not lesser gods, and not created things" cut. Text now says the teachers did not all speak of this in one way, and gives Origen: the Father the only true God, the Son God by sharing in his divinity (same words as dw.jesus). Source row for Origen on John II added | anf09 22535-22545 |
| 8 | methexis scope | alx.term.methexis plain_meaning; use_note.means | by-nature/by-grace line credited to Athanasius ("He drew the line this way"); plain meaning keeps only the shared sense | npnf204 43555-43578 |
| 9 | Nicaea in dw.god | alx.dw.god text; use_note.not_for[0] | parenthesis cut; guard now "stated in one agreed form in these years" | n/a |
| 10 | "after 325" | alx.term.logos senses.translational; use_note.not_for[2]; body note | "at Nicaea in 325, 'of one substance with the Father'"; "the Nicene phrase" | npnf214 2412 |
| 11 | Gregory card | alx.story.gregory-formation historians_conclude | Documented; "puerile or bordering on flattery" given to Gregory himself ("I know not" whether his speech holds such things); editors' "abounds with faults" and "evident sincerity and heartfelt gratitude" | anf06 763-772; 4208-4212 |
| 12 | NPNF editor; Chronicle | alx.story.leonides-martyrdom, alx.story.arsinoite-conference historians_conclude | "McGiffert, the NPNF editor"; "Eusebius's own Chronicle agrees"; Eusebius's own "tenth year of the reign of Severus" now cited first | npnf201 32523; 32433-32459; 41225-41262 |
| 13 | Leonides modern_contrast | alx.story.leonides-martyrdom modern_contrast | now says Eusebius admires the boy's zeal and piety and credits Providence, through his mother, with stopping him; "PREVENTED, not admired" and "This world's own record" gone | npnf201 32523-32565 (VI.2.3-6) |
| 14 | plague year | alx.quote.dionysius-plague use_note.years; body note; alx.story.plague-nursing text and telling | years {262, 263} (matches plague-nursing and dw.suffering 263); "about the year 260" in plague-nursing text/telling and the quote's body note changed to "By the Easter of 263" / "of 263", because McGiffert dates the letter just before Easter 263 | npnf201 41020-41036 |
| 15 | readability | alx.story.arsinoite-conference, alx.quote.clement-schoolmaster, alx.story.leonides-martyrdom (historians_conclude), alx.term.oikos senses.informational | rewritten; scores below | n/a |
| 16 | stray period | alx.term.methexis senses.evidential | `"sons by nature".` | npnf204 43575 |
| (c) | Gregory, Leonides | see 11, 12 | done | |
| record-talk (Mark, 2026-12-16) | lines I edited | all of the above | none of "our record", "survives", "our sources", "attested", "documented", "reaches us", "has come down to you" is in a line I wrote; the one "well attested" in an edited line (force description) was reworded. Other record-talk across alx is left for the sweep | |
| tidy | live-record commentary | alx.term.baptism, alx.term.methexis, alx.term.episkopos body | "Imported from the old system ... at Mark's direction" paragraphs removed (the commentary check flagged them) | |

### The 26 cards (historians_conclude, rating, source used)

All ratings are from the five-level list. "Doc" and "lexicon" references are gone from every one.

| id | rating (was) | source now |
|---|---|---|
| alx.quote.a-doctrine-they-would-not-have-taught | Documented (WA) | Contra Celsus Preface 1 and II.1: written at Ambrose's request against Celsus's A True Discourse (anf04 35886, 39095) |
| alx.quote.appointed-by-the-fathers-to-be-read | Documented (WA) | Letter XXXIX heading "For 367"; section 7 (npnf204 68711-68718, 68817-68823). The claim is narrowed to the date and to what Athanasius says; he gives no date for the Fathers' appointment |
| alx.quote.athanasius-fountains | Documented (WA) | same letter, sections 6-7 (npnf204 68808-68823) |
| alx.quote.clement-instructor | Documented (WA) | editor's introduction (anf02 14907-14912); Paedagogus I.1 "to improve the soul, not to teach" (18691-18693). Setting line also fixed |
| alx.quote.clement-new-song | Documented (WA) | editor's introduction (anf02 14893-14903); Protrepticus I |
| alx.quote.clement-possessions | Documented (WA) | Quis Dives 14-16 (anf02 56500-56558) |
| alx.quote.clement-rash-martyrdom | Documented (WA) | Stromateis IV.4 (anf02 37790-37827) |
| alx.quote.gregory-spark | Documented (WA) | anf06 introduction 763-772; Address 4208-4212 |
| alx.quote.origen-gospel-firstfruits | Documented (WA) | Commentary on John I.4, I.6 (anf09 20455-20464, 20556-20582) |
| alx.quote.origen-scripture-senses | Documented (WA) | Philocalia I.11 (line 76); De Principiis IV.1.11 (anf04 33480-33490) |
| alx.quote.to-believe-or-disbelieve | Documented (WA) | Stromateis IV.24 (anf02 40325-40340) |
| alx.story.didymus-meeting | Documented (WA) | Palladius IV (line 211); Theodoret's editor (npnf203 15045-15048). "About fifty years as head" is not in any vendored source and was dropped |
| alx.story.john-young-robber | Documented (WA) | Quis Dives 42 (anf02 57244-57250). Claim narrowed to what Clement says of the story's handing down; whether it happened is not claimed. The story record itself stays Widely Accepted |
| alx.quote.couches-and-trenchers-and-bowls | Documented (Documented) | Paedagogus II.3 (anf02 22105-22140); the old claim about "meagre remains" is not in the Library |
| alx.story.plague-nursing | Documented (Documented) | HE VII.22 and McGiffert's note (npnf201 41020-41036, 41040-41127) |
| alx.quote.no-sun-no-moon-no-sky | Documented (DMR) | De Principiis IV.1.16 (anf04 33725-33740) |
| alx.quote.timothy-ordinary-questions | Documented (DMR) | Canonical Answers heading (npnf214 44104-44109). The old claim about believers formed by belonging is not in the Library |
| alx.story.potamiaena | Documented (DMR) | HE VI.5 and McGiffert's note (npnf201 32925-32995); Palladius III (lines 205-207) |
| alx.quote.dionysius-nepos | Documented (Contested) | HE VII.24.1-3 and editor's notes (npnf201 41225-41262, 41283-41300). The old "allegory ruled the literate tradition" claim is not in the Library and was cut |
| alx.quote.origen-punishment-heals | Documented (Contested) | Philocalia XXVII.4-5 (lines 433-434). Card states only what the passage says, with Origen's own "perhaps" and "it may be"; the universal-restoration question stays in `open` |
| alx.quote.ecclesiastical-and-apostolical-tradition | Documented (Contested) | De Principiis Preface 2-3 (anf04 22419-22453); Rufinus's Book III preface (anf04 27800-27810) |
| alx.story.origen-demetrius | Widely Accepted (WA) | HE VI.8.4-5; McGiffert's note (npnf201 33217-33233, 51969-52090) |
| alx.story.origen-daring-deed | Contested (Contested) | McGiffert's note on VI.8.1 (npnf201 33142-33150). Contested kept: the editor himself reports that scholars doubted the act |
| alx.quote.dionysius-plague | Documented (Documented) | HE VII.22 and McGiffert's note (npnf201 41020-41036, 41084-41090) |
| alx.quote.demetrius-accused-him-bitterly | Contested (Contested) | HE VI.8.4-5; McGiffert's note. Doc_05 removed |
| alx.quote.clement-bee | Inferential-Thin (Contested) | anf02 editor's note (27489, "Most likely Pantænus"); HE V.11.2 (npnf201 28700-28703, "It seems to me"). The identification is a guess by Eusebius and his editor, and nothing vendored shows a formal school, so the rating is Inferential-Thin; the school dispute among modern scholars is not in the Library and is no longer cited |

### Quotes re-verified

- All 24 quote records I touched this round (every quote record in the 26-card list that is a quote, plus clement-schoolmaster, athanasius-made-god, athanasius-death-trampled-down, the-grades-here-in-the-church): `text` checked with `engine.m1.quote_verbatim.verify_quote_text` against the vendored volumes. All VERIFIED. No quote `text` was edited.
- Quoted phrases in every added line (cards, loci, new source record) were checked by a normalized substring search of the vendored files (notes kept and notes stripped); all found, including "The recalcitrant bishops with Arius and some others were sent into exile" and "instead of granting me a hearing, he sent me away into Gaul". Line ranges for each cited locus were rechecked against the file text; four ranges were corrected (Letter XXXIX heading 68711-68718; Theodoret note 15045-15048; Leonides VI.2.2 line 32523; the Prolegomena exile note).

### Readability of the new lines (score_turn)

arsinoite card FK 8.1, FRE 60.2; clement-schoolmaster card FK 6.8, FRE 64.1; leonides card FK 6.7, FRE 61.2; oikos informational FK 7.3, FRE 68.3. Every one of the 26 new cards scores FK <= 10 and FRE >= 60 (several sit under FK 8, which is reported, not a failure). Also scored: dw.god text, was-jesus-god text, church-failure positions[2], methexis plain_meaning, all pass.

### Gate results

- `python -m engine.m10.cli records alx`: PASS (first run caught `question-ending` on a dw.god position ending in "how"; reworded).
- `python -m engine.m10.cli regate alx --base origin/main`: PASS. Two first-run failures were mine (church-failure positions[2] FRE 48.0; was-jesus-god positions[0] FRE 55.2); both rewritten. The "not a regression" notes are old failures on records I did not touch.
- `python3 tools/check_live_commentary.py --surface records --base origin/main`: no alx REWRITE or ROUTE line remains (the three mark-provenance lines were removed). The one alx line is PROTECTED (iso-date) in the new source record's frontmatter.

### Could not ground in the Library

- "Nautin disputed its authorship and date" (gregory-spark and gregory-formation `open`, and the Address source record's divergence_note): Nautin is not vendored. Left in `open` as the review asked; unverified.
- The scholarly dispute over a formal Alexandrian school (alx.contested.didaskaleion-institution, van den Broek, van den Hoek, Scholten): not vendored. clement-bee no longer cites it.
- Didymus "head of the teaching tradition for about fifty years", Timothy "most believers formed by belonging", couches "meagre Christian remains", Dionysius-nepos "allegory ruled the literate tradition": no vendored passage; claims dropped, not rewritten.
- `sources.whose_view`, `sources.setting` and `sources.open` on the 26 cards still cite Doc_02, Doc_05 or Doc_09 in places. The review asked only for the claim and rating to be re-grounded; those lines are left for the later sweep.
- Socrates: removed from church-failure instead of widening its source record's scope (that needs a logged decision I cannot write).
- Eusebius's own Chronicle: not vendored; the second-witness claim is stated as McGiffert's report.
- The `alx.term.oikos` translational line and other record-talk ("not attested" and the like) outside the lines I edited remain for the sweep.

### Needs Opus rendering

None.

## Round 3

Applied the round-2 recheck record findings 1-4. Finding 5 (tracker) is not in this round.

| Record | Change |
|---|---|
| alx.story.arsinoite-conference | `sources.historians_conclude` now reads "McGiffert's NPNF notes to HE VII.24, npnf201 lines 41225-41262 and 41292-41296". The project-record pointer (alx.contested.allegory-from-within) is dropped; the claim rests on the vendored note. |
| alx.quote.clement-bee | Card adds that Eusebius notes Clement names Pantaenus as his teacher in the Hypotyposes (HE V.11.2, npnf201 28690-28703; the editor's note says the passage is not preserved). Rating changed from Inferential-Thin to Widely Accepted, matching alx.figure.pantaenus. "Clement's words here do not describe a school" kept. |
| alx.story.plague-nursing | `text` and `telling` now say "By about the Easter of 263". |
| alx.quote.dionysius-plague | Body now says "the plague described in his letter of about 263", not "the plague of 263". Years {262, 263} unchanged. |
| alx.quote.clement-schoolmaster | Card's last sentence now: "He says Clement knows no justification apart from Christ's merits." (editor, anf02 31722-31738). Surrounding sentences split to hold FRE 60: FK 5.6, FRE 71.7, no failures. |

Quotes: no quote `text` or `modern_rendering` was changed. Gates: `records alx` PASS; `regate alx --base origin/main` PASS (remaining notes are old failures on untouched records).

## Fit-to-gate pass (cosmetic)

Wording and length only; no claim, name, date, number, rating, source, quote or limit changed. modern_rendering and quote text untouched. Card words are counted as the reading-card gate counts them (card text lines plus historians_conclude.text, not sources). Where a sentence was cut, the claim it carried is still stated in another line of the same card or record, named in the last column.

| record id | field | words before | words after | what was cut |
|---|---|---|---|---|
| alx.term.methexis | use_note.means | 25 | 25 | full stop joined to the next clause with 'which' (two sentences to one) |
| alx.quote.a-doctrine-they-would-not-have-taught | reading_card.historians_conclude | 28 | 21 | 'as a reply to' wording and 'by pointing to what the disciples did' |
| alx.quote.a-doctrine-they-would-not-have-taught | reading_card.source_says | 24 | 23 | 'the rising' to 'it' |
| alx.quote.a-doctrine-they-would-not-have-taught | reading_card.open | 10 | 8 | repeated 'it is' |
| alx.quote.a-doctrine-they-would-not-have-taught | reading_card.reads_differently_today | 25 | 21 | 'know' and 'the disciples' (said in source_says) |
| alx.quote.appointed-by-the-fathers-to-be-read | reading_card.historians_conclude | 25 | 16 | sentence repeating source_says (Fathers appointed books for newcomers) |
| alx.quote.appointed-by-the-fathers-to-be-read | reading_card.reads_differently_today | 28 | 27 | two sentences joined, 'read to' |
| alx.quote.athanasius-death-trampled-down | reading_card.setting | 24 | 20 | two sentences folded into one dating clause |
| alx.quote.athanasius-death-trampled-down | reading_card.historians_conclude | 30 | 19 | restatement of 'death is scorned, so Christ has beaten it' (in source_says) |
| alx.quote.athanasius-fountains | reading_card.historians_conclude | 26 | 25 | 'that' and 'the' |
| alx.quote.athanasius-fountains | reading_card.reads_differently_today | 16 | 15 | 'because' |
| alx.quote.athanasius-made-god | reading_card.setting | 27 | 23 | two sentences folded into one dating clause |
| alx.quote.athanasius-made-god | reading_card.historians_conclude | 36 | 32 | 'to', 'a like line' |
| alx.quote.athanasius-made-god | reading_card.whose_view | 14 | 3 | Clement/Origen echo, already in historians_conclude |
| alx.quote.athanasius-made-god | reading_card.open | 12 | 10 | word order |
| alx.quote.athanasius-made-god | reading_card.reads_differently_today | 23 | 20 | 'becoming', 'word' |
| alx.quote.clement-bee | reading_card.setting | 12 | 11 | 'by' |
| alx.quote.clement-bee | reading_card.source_says | 31 | 28 | 'their', 'and', 'found' kept; dash list tightened |
| alx.quote.clement-bee | reading_card.contributes | 12 | 11 | 'the teacher's' to 'teacherly' |
| alx.quote.clement-bee | reading_card.whose_view | 12 | 11 | 'written' |
| alx.quote.clement-bee | reading_card.reads_differently_today | 26 | 20 | 'not a belittling nickname' (restates 'high praise') |
| alx.quote.clement-bee | reading_card.historians_conclude | 47 | 27 | 'does not name this teacher' and 'does not describe a school' (in source_says and open) |
| alx.quote.clement-new-song | reading_card.reads_differently_today | 25 | 24 | 'His music' to 'Orpheus' |
| alx.quote.clement-new-song | reading_card.historians_conclude | 22 | 19 | sentence joined |
| alx.quote.clement-possessions | reading_card.source_says | 21 | 19 | 'by the user's choice' to 'as used' |
| alx.quote.clement-possessions | reading_card.reads_differently_today | 24 | 23 | 'So' |
| alx.quote.clement-possessions | reading_card.historians_conclude | 37 | 22 | wealth-as-tool sentence (in source_says) |
| alx.quote.clement-schoolmaster | reading_card.setting | 13 | 12 | 'in' before Stromateis |
| alx.quote.clement-schoolmaster | reading_card.reads_differently_today | 24 | 22 | sentence joined |
| alx.quote.clement-schoolmaster | reading_card.historians_conclude | 37 | 17 | philosophy/law sentences (in source_says) |
| alx.quote.couches-and-trenchers-and-bowls | reading_card.historians_conclude | 31 | 18 | 'household goods' and 'no church buildings' (in reads_differently_today) |
| alx.quote.demetrius-accused-him-bitterly | reading_card.open | 13 | 8 | 'human weakness' reading (shown in historians_conclude) |
| alx.quote.demetrius-accused-him-bitterly | reading_card.reads_differently_today | 27 | 23 | 'which Demetrius first praised' (in source_says) |
| alx.quote.demetrius-accused-him-bitterly | reading_card.historians_conclude | 37 | 32 | 'turned on Origen' (in source_says) |
| alx.quote.gregory-spark | reading_card.whose_view | 11 | 9 | 'at Caesarea' (in setting) |
| alx.quote.gregory-spark | reading_card.reads_differently_today | 19 | 18 | 'a' |
| alx.quote.gregory-spark | reading_card.historians_conclude | 28 | 26 | 'full of thanks' to 'thankful' |
| alx.quote.no-sun-no-moon-no-sky | reading_card.setting | 13 | 10 | 'in Book IV of' to 'IV' |
| alx.quote.no-sun-no-moon-no-sky | reading_card.whose_view | 14 | 13 | 'own' |
| alx.quote.no-sun-no-moon-no-sky | reading_card.reads_differently_today | 30 | 23 | 'made against literal readers' (in whose_view) |
| alx.quote.origen-scripture-senses | reading_card.source_says | 18 | 12 | 'flesh, soul and spirit' (quoted in historians_conclude) |
| alx.quote.origen-scripture-senses | reading_card.whose_view | 11 | 11 | wording only |
| alx.quote.origen-scripture-senses | reading_card.reads_differently_today | 23 | 22 | 'the' |
| alx.quote.origen-scripture-senses | reading_card.historians_conclude | 34 | 33 | 'more' |
| alx.quote.timothy-ordinary-questions | reading_card.historians_conclude | 31 | 17 | 'bishop's rulings, not lay voices' (in whose_view) |
| alx.story.arsinoite-conference | reading_card.source_says | 24 | 18 | 'split churches' (in open) |
| alx.story.arsinoite-conference | reading_card.contributes | 19 | 10 | 'did not end the belief everywhere' (in historians_conclude) |
| alx.story.arsinoite-conference | reading_card.reads_differently_today | 24 | 23 | 'patient' (in contributes) |
| alx.story.didymus-meeting | reading_card.historians_conclude | 34 | 13 | meetings and blindness (in source_says) |
| alx.story.john-young-robber | reading_card.setting | 17 | 15 | 'handed down' (quoted in historians_conclude) |
| alx.story.john-young-robber | reading_card.historians_conclude | 34 | 19 | 'names no earlier witness' and Smyrna note (in whose_view and open) |
| alx.story.leonides-martyrdom | reading_card.open | 24 | 21 | 'through his mother' (in source_says) |
| alx.story.leonides-martyrdom | reading_card.historians_conclude | 34 | 33 | 'He' and 'own' |
| alx.story.potamiaena | reading_card.historians_conclude | 39 | 10 | Eusebius/'they say' and Palladius sentences (in source_says and open) |

Card totals (before / after): a-doctrine-they-would-not-have-taught 133/119; appointed-by-the-fathers-to-be-read 129/119; athanasius-death-trampled-down 133/118; athanasius-fountains 121/119; athanasius-made-god 144/120; clement-bee 152/120; clement-new-song 122/118; clement-possessions 137/119; clement-schoolmaster 161/138; couches-and-trenchers-and-bowls 129/116; demetrius-accused-him-bitterly 133/119; gregory-spark 123/118; no-sun-no-moon-no-sky 130/119; origen-scripture-senses 128/120; timothy-ordinary-questions 129/115; arsinoite-conference 134/118; didymus-meeting 128/107; john-young-robber 136/119; leonides-martyrdom 139/135; potamiaena 139/110.

Not brought under 120 without dropping a claim, left as they were found apart from the repetition cuts above: alx.quote.clement-schoolmaster (138; the source_says line alone carries 50 words of distinct claims) and alx.story.leonides-martyrdom (135). Both are flagged for a decision, not trimmed further.

### The two cards the fit-to-gate pass could not trim (orchestrating session, Opus, 2026-12-16)

Trimmed to the 120-word ceiling by cutting restatement only; every claim stays.

| record id | words before | after | what was cut |
|---|---|---|---|
| alx.quote.clement-schoolmaster | 138 | 120 | "Clement says … Then he adds … it was given to the Greeks" folded into "God caused it by consequence, or 'Perchance' gave it directly"; setting drops "Clement," and "in"; "and kept him in line … or headmaster"; "nearby" in open |
| alx.story.leonides-martyrdom | 135 | 120 | the date sentence joined; "Only Eusebius tells the household details" carried by whose_view ("Eusebius alone tells it"); "writing", "about"; "costing a family its father" to "taking a family's father" |

## Fit-to-gate pass: restorations after review

The Opus verification (`reviews/V7_fit-to-gate_verification.md`, REVISE) found five cards where the pass had lost a claim, changed a meaning or broken grammar. The cards were restored with the reviewer's wording, and the Opus recheck (`reviews/V7_fit-to-gate_R2_recheck.md`) passed. Under the Library Decision Log ruling of 2026-09-29, the pass started a new review cycle, so the verification is round 1 and the recheck is round 2.

| record id | field | restored |
|---|---|---|
| alx.quote.clement-bee | historians_conclude | "Eusebius says Clement names Pantaenus as his teacher elsewhere and, 'it seems to me', means him here; …" (grammar fixed, and "here" is back) |
| alx.story.leonides-martyrdom | whose_view | "Eusebius alone tells the household details, …". The date is written "201-202" to keep the card at 120 words. |
| alx.story.potamiaena | historians_conclude | "Palladius tells her story differently, and the editor says he cannot judge which details are true." |
| alx.quote.a-doctrine-they-would-not-have-taught | source_says | "…did not invent the rising." |
| alx.quote.no-sun-no-moon-no-sky | reads_differently_today | "only written" becomes "but written" |
| alx.quote.clement-schoolmaster | source_says, historians_conclude, open, reads_differently_today, setting | "and 'Perchance' also directly"; "Clement, the editor says, uses 'justified' loosely, knowing no justification apart from Christ's merits."; "nearby" is back; "and kept him in line" is back. "headed" and "the" are dropped from setting, so the card stays at 120 words. |

Final word counts: 117, 120, 116, 120, 119 and 120. The alx.quote.demetrius-accused-him-bitterly finding was minor and is left as it is: no claim is lost, and round 1 did not require a fix.

## Changes outside the wording pass

- `alx.source.athanasius-apologia-contra-arianos` was given its `shelf_row` (`npnf204_athanasius--defence-against-the-arians-apologia-contra-arianos`), which the m9 shelf-row check requires on a vendored source record. This adds no claim.
- The live11 replay tests (`engine/m4/tests/test_live11_fixes.py`, `test_live11_retest_fixes.py`) each count one more cut. pahc Q1's recorded sentence says no one wrote out how the Son and the Father are both God, but the fixed `pahc.witness.jesus-as-god` now gives Justin's account, so the absence rule withholds the sentence. The cuts go from 54 to 55 and from 23 to 24.
