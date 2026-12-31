missed_sources: 7
row_faults: 10

# Research check: the Easter quarrel under Victor

Checked: `Research.md` in this folder, against `steps/research.md`, `Focus.md`, `standard/rigor.md`, the census entries for `post-apostolic-house-church` and `polycrates-of-ephesus`, and the Library (`cic/texts/`). `python checks/check_record.py --research <folder>` printed two `look` lines only (quotes 1 and 5: the Greek originals). Both were opened by eye. Each is at its lines: ANF 8 72579-72581 (the file adds a breathing mark, ᾽Αῤῥ-, that the research leaves out) and NPNF 2.1 31613-31623 (the Greek is broken across lines and garbled in print). Neither is a fault.

The sweep was run again by name and by key words, not by the file's own list: Anicetus, Polycrat-, Victor/Vietor, Pascha/Passover/fourteenth, Apolinaris/Apollinaris, Chronicon Paschale, Anatolius, Blastus, ἀληθινὸν πάσχα, and the collections ANF 2, 5, 6, 8, Otto, Routh, PL 23 and NPNF 2.1-2.4. `cic/engine/shelf_leads.py` was not run: its index is not built, as the research file says.

## Missed sources

M1. **The Paschal Canon under the name of Anatolius, chapter X.** A Latin work. `anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml` 15096-15127. It names both men and says how the quarrel was settled:

> "Whence, also, a certain contention broke out between the successors of these, namely, Victor, at that time bishop of the city of Rome, and Polycrates, who then appeared to hold the primacy among the bishops of Asia. And this contention was adjusted most rightfully by Irenæus, at that time president of a part of Gaul, so that both parties kept by their own order, and did not decline from the original custom of antiquity." (15109-15119)

It also says the bishops of Asia took their rule from "the evangelist John, who leant on the Lord's breast" (15099-15102). It gives the Sunday side a reason: one party passes the day of the Passion "as one replete with sadness and grief", and holds that the mystery should be kept only on the Lord's day, "on which the resurrection of the Lord from death took place" (15122-15127). What it adds: a second later witness to how the quarrel ended. It contradicts the file's claim (Do not say; Their own weight; What came of them) that only Michael the Syrian says how it ended. It also gives a reason for the Sunday in words other than Constantine's. Authorship and date need their own confidence rating (Contested), with no modern dating carried into the brief.

M2. **Apolinaris, bishop of Hierapolis, On the Passover: two fragments.** These are kept in the preface of the Chronicon Paschale. The file lists that chronicle as "not found in the Library", but these fragments are held. English: `anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml` 72491-72513. Greek: `apologists-fragmentary_reliquiae-sacrae-vol1-lat-grc_routh1846.txt` 9009 ff., 9069 ff., and `apologists-fragmentary_reliquiae-corpus-apologetarum-vol9-grc-lat_otto1872.txt` 24753 ff., 24803 ff.

> "There are, then, some who through ignorance raise disputes about these things ... and say that on the fourteenth day the Lord ate the lamb with the disciples, and that on the great day of the feast of unleavened bread He Himself suffered; and they quote Matthew as speaking in accordance with their view." (72491-72498)
> "The fourteenth day, the true Passover of the Lord; the great sacrifice, the Son of God instead of the lamb ..." (72502-72513)

What it adds: an Asian bishop of the generation before Victor, in his own words, on the Passover dispute in Asia. He was Melito's neighbor, and Eusebius lists him among the bishops of Hierapolis. Which side he took is not said, so the row must not place him on either side.

M3. **Hippolytus, fragment kept by the Chronicon Paschale (from Against All Heresies).** `anf05_hippolytus-cyprian-caius-novatian.xml` 25154-25171.

> "I perceive, then, that the matter is one of contention. For he speaks thus: Christ kept the supper, then, on that day, and then suffered; whence it is needful that I, too, should keep it in the same manner as the Lord did. But he has fallen into error ..." (25160-25168)

What it adds: the fourteenth-day keepers' own reason, as an opponent quotes it. No row in the file gives their reason beyond "according to the Gospel" (R9). Their reason must stand in the record before the brief cuts any act that it explains (`Focus.md`, The record whole).

M4. **Jerome, Lives 34, on Victor.** The file lists it under S7 but gives it no row. `jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt` 53460-53463:

> "Vietor, tertius decimus Romane urbis episco- pus ?,super quistione Pasche et alia quedam scribens opuscula ?, rexit Ecclesiam sub Severo principe ? annis decem."

What it adds: a later witness that Victor himself wrote on the Pascha question and on other small works. It also gives a third placing of his years ("under Severus", ten years) for the Dates table, beside R28, R42 and R47. Victor still has no word of his own in the Library, but the file's account of him should include this.

M5. **Eusebius on Clement of Alexandria's On the Passover.** `npnf201_eusebius-church-history-life-of-constantine.xml` 25807-25809 (IV.26.4: Clement "refers to this work", Melito's, "in his own discourse On the Passover") and 34261-34266 (VI.13.9: in it "he mentions Melito and Irenæus, and certain others, and gives extracts from their writings"). Clement's own fragments on the Pascha are held at `anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` 55493-55510. What it adds: a later echo. Alexandria answered Melito's Asian book and used Irenaeus. These lines belong under What came of them.

M6. **Sozomen VII.19, the rest of the passage used for R48.** `npnf202_socrates-sozomen-ecclesiastical-histories.xml` 41776-41782:

> "For as the bishops of the West did not deem it necessary to dishonor the tradition handed down to them by Peter and by Paul, and as, on the other hand, the Asiatic bishops persisted in following the rules laid down by John the evangelist, they unanimously agreed to continue in the observance of the festival according to their respective customs, without separation from communion with each other."

What it adds: a second late witness (with R49 and M1) to an ending in which each side kept its own custom. Sozomen claims Peter and Paul for one side and John for the other.

M7. **Michael the Syrian, the lines before R49.** `michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt` 14850-14857: the Palestinian bishops "décrétèrent qu'on devait la faire après la Pâque, et ils envoyèrent des lettres en tous lieux. Victor de Rome et Irénée de Lyon statuèrent de même qu'on devait observer ce qu'ils avaient appris des [apôtres] Pierre et Paul." What it adds: it makes Irenaeus a joint maker of Victor's decree. This must go in the Do not say list beside R49.

Also noted, not counted: Eusebius's own framing lines in S4 at 31315-31317 (the letter went "to Victor and the church of Rome") and 31403-31404 (the bishops "who were present with him and thought as he did") have no row. R12 covers the second in Polycrates's own words.

## Sides missed

- **Their own voice (the fourteenth-day keepers).** Polycrates is held whole. Their own reason, though (to keep the day as the Lord kept the supper and suffered), is held only in an opponent's quotation (M3), and the file does not row it. Apolinaris (M2) is a further Asian voice of the time before Victor.
- **Their opponents' (the Sunday side).** The file has one own-voice row (R27). M1 gives that side's reason in a later writer's words (sorrow on the day of the Passion, joy on the day of the resurrection). The file's only reason for the Sunday, besides "apostolic tradition", is Constantine's of 325. That keeps the Do not say row on "a Jewish custom" true, but it leaves the Sunday side with no reason of its own on record.
- **Victor's.** None held, as the file says. M4 should be added.
- **Outsiders'.** No outsider (non-Christian) source is held or known. The file should say so once.
- **Later writers'.** M1, M5, M6 and M7 are missing.

## Row faults

F1. **R7, rendering adds a word.** "wore the priest's gold plate". Neither Polycrates's Greek (πέταλον, ANF 8's note 3778, 72596-72598) nor McGiffert's English ("the sacerdotal plate", 31332-31333) says gold. "Auream laminam" is Jerome's Latin (PL 23 55129-55130). Jerome's own editor notes that Polycrates "nec auream laminam dicit" (55166-55168). Mend: "wore the priest's plate". In Words to explain, "the priest's plate" may say what the high priest's plate was (Exodus), but not as Polycrates's word.

F2. **R20, rendering follows the wrong reading.** The quoted line says "nor did they permit those after them to do so". The rendering says "those with them", which is Rufinus's Latin reading (ANF 1 54640-54642: "the ordinary text has μετ' αὐτούς, i.e., after them"). The row's own confidence note says the Greek reads "after them". Mend: render "those after them", and keep the note on Rufinus. The phrase "stood out the more" for "was more opposed to" also comes from McGiffert's note (31542-31549), not the line. Render it "though keeping it was the more at odds with those who did not keep it".

F3. **R38, rendering drops clauses.** The canon puts laymen out of communion only "εἰ ἐπιμένοιεν φιλονεικότερον ἐνιστάμενοι πρὸς τὰ καλῶς δεδογμένα" (if they persist in contentiously opposing what was well decreed, 37999-38000). It condemns a clergyman who, "ἐπὶ διαστροφῇ τῶν λαῶν, καὶ ταραχῇ τῶν ἐκκλησιῶν, ἰδιάζειν" (to the perversion of the people and the disturbance of the churches, acts on his own, 38001-38002), keeps the Pascha with the Jews. The rendering keeps neither condition. The row's lines are also off: the canon begins at 37997, not 37994, and its sentence on clergy runs to 38003 ("ἀλλότριον ἔκρινε τῆς ἐκκλησίας"). Mend: quote and render both conditions, and set the lines to 37997-38003.

F4. **R34, and its line in What came of them, misread Firmilian's purpose.** Firmilian brings up Rome's differences over the days of Easter to show that "eos autem qui Romae sunt non ea in omnibus obseruare quae sint ab origine tradita et frustra apostolorum auctoritatem praetendere" (those at Rome do not keep in all things what was handed down from the beginning, and claim the apostles' authority in vain, 16084-16085). He writes this against Stephen of Rome, who broke the peace (16093). The row drops this. What came of them lists it as "Irenaeus's argument ... carried on". Firmilian names neither Irenaeus nor Victor. Mend: quote and render the opening clause and the line on Stephen. Rate what Firmilian says as Documented. Move the use under What came of them to "differences over Easter used against Rome's claim to the apostles' tradition".

F5. **R39, rendering puts a gloss in place of Epiphanius's own reason.** The bracket "[in keeping the Pascha on one day a year]" stands where his own words follow: they go astray "διὰ τὸ μὴ τῇ ἀκολουθίᾳ καὶ τῇ διδασκαλίᾳ τοῦ θεσμοῦ προσανέχειν, Ἰουδαϊκοῖς ἔτι μύθοις προσανέχοντες" (by not holding to the order and teaching of the ordinance, still clinging to Jewish myths, 18906-18908). Mend: quote and render that clause, setting the lines to 18906-18910.

F6. **R28, wrong cross-reference.** "Contested beside ... the Book of the Popes (R45)". The Book of the Popes is R47; R45 is Jerome on Polycrates. Mend: R47. Add M4's "under Severus" here too.

F7. **Do not say, "Polycrates refused Victor's order".** The right wording given there ends "Victor's threat came after the letter". Polycrates's own letter says he is "not affrighted by terrifying words" (R11, 31398-31399), so words meant to frighten came before the letter. What came after it (Eusebius, R14) is Victor's attempt to cut Asia off. Whose the terrifying words were, the letter does not say. Mend: "Victor's attempt to cut Asia off came after the letter (R14). The letter already speaks of 'terrifying words', without saying whose (R11)."

F8. **Their own weight, the lopsided statement, overstates Victor's silence.** "His act is known only from Eusebius's one sentence (R14)." Polycrates's own letter shows that Victor asked him to call the bishops together ("whom I summoned at your desire", R12). Jerome says Victor wrote on the question (M4). Mend: "Victor speaks nowhere. His letters are lost. Polycrates's letter shows that Victor asked for the Asian meeting (R12), and Eusebius alone tells his attempt to cut Asia off (R14)." The count stays as it is (Victor: 0 own rows). Once M1 and M3 are added, the same paragraph should also say that the Sunday side's reason survives only in a later Latin writer, and the fourteenth-day keepers' reason only in their opponent's quotation.

F9. **Not held, and the sweep, are wrong about the Chronicon Paschale.** The file says the chronicle "which keeps fragments of Apolinaris of Hierapolis and others on the Passover: not found in the Library". The chronicle itself is not held, but its fragments of Apolinaris (M2), Hippolytus (M3) and Clement (M5) are. Mend: correct the line and add the rows.

F10. **R41, rendering adds a word.** "In that judgment even those who differed from them did not give Victor their hands." The Latin is "In qua sententia hi, qui discrepabant ab illis, Victori non dederunt manus" (53640-53641). There is no "even". Mend: "those who differed from them did not give Victor their hands (did not agree with him)".

## Twelve rows tested at their lines

| Row | Copied exactly | Confidence | Rendering keeps every clause |
|---|---|---|---|
| R1 | yes (31136-31140, 31216-31218) | right | yes |
| R4 | yes (31265-31298) | right | yes |
| R6 | yes; Greek at ANF 8 72579-72583 | right | yes |
| R7 | yes | right | no: F1 |
| R8 | yes; Greek at Otto 22685-22688, Routh 6668-6670 | right | yes ("visit" for ἐπισκοπήν is sound) |
| R10 | yes; Holl 18994 | right; the ἤρνυε / ἤρτυε note checked at ANF 8 72618 | yes |
| R11 | yes; the Greek column at 55154-55156 does read ἄλλον | right | yes |
| R14 | yes (31415-31419); Greek in McGiffert's note | right | yes |
| R20 | yes | right | no: F2 |
| R23 | yes; ANF 1 54661-54666 | right | yes |
| R34 | yes (16084-16092) | right | context dropped: F4 |
| R38 | yes | right | no: F3 |

Also opened: R13, R17, R18, R19, R21, R22, R26, R27, R29, R30, R32, R33, R35, R36, R37, R39 (F5), R40, R41 (F10), R42, R43, R44, R45, R46, R47, R48, R49, R50. Every line was found at its file and lines.

## Rows rated Contested

R14 (in part), R17, R18, R21, R23, R28, R40, R42, R44, R46, R47, R48, R49, R50: each says how the sources differ. R28's cross-reference is wrong (F6).

## The other sections

- **Home.** Sound. The census gives `post-apostolic-house-church` 70-200, "Antioch, Asia Minor, Rome", and years "to the Easter quarrel, about 189". `polycrates-of-ephesus` is `toldWithin` it. The ruling of 2026-12-10 is in the Decision Log. The entries set aside each have a reason.
- **Nothing invented.** No row states a motive, number or detail that its lines do not hold, apart from the renderings at F1, F2 and F10. Modern opinion is kept in Not for the brief.
- **Do not say.** Thorough, apart from F7. Once M1, M4, M6 and M7 are added, it needs these rows:
  - "Irenaeus settled the quarrel, and each side kept its custom" (as plain fact): this is told only by the Latin canon under Anatolius's name and by Sozomen, both late.
  - "Victor wrote nothing on it": Jerome says he did.
  - "Irenaeus decreed with Victor": Michael the Syrian alone says so, and Irenaeus's own letter pleads against Victor.
- **Writers named aloud, and why.** Sound. Add the Anatolius canon (sources differ on how it ended; it can stay off the plan unless the ending is told) and Apolinaris (one Asian voice before Victor; can stay off).

## Mends needed (for the next hand, by `steps/research-check.md`)

This check does not edit `Research.md`. A fresh Opus hand adds M1-M7 as `steps/research.md` requires (rows, Sources held, core rows for M2 if it is rated an Asian own source, Their own weight recounted, What came of them, Connections). The same hand mends F1-F10, then runs `python checks/check_record.py --research <folder>` until it prints no line but `look`.
