# ijc.story.letter-that-outranked-a-council

Sentences read: 27 | supported+fair: 19 | stretch: 1 | unsupported: 2 | contradicted: 4 | false limit: 1 | rests on unvendored/editor: 0 | changed: 8 | held: 2

## Changes
1. Field `text`. OLD: "Long before Damasus built in stone, and before Leo wrote his Tome". NEW: "Long before Damasus, and before Leo wrote his Tome". Class: unsupported specific ("built in stone", the Damasine inscriptions). Searched Jerome De viris 103 (npnf203; it names verse-making, no inscription, as `ijc.term.martyrium` also notes), Theodoret, Socrates, Sozomen and Ammianus for Damasus: no vendored passage tells of his building or his inscriptions.
2. Field `text`. OLD: "And the letter survives only because Athanasius himself quoted it at length, years later, while defending his own restored standing." NEW: "And we know the letter because Athanasius himself quoted it at length, years later, while defending his own restored standing." Class: stretch (archivist talk, "survives", ruled out for this voice; and "only because" is too strong, since Socrates II.15-17 and Sozomen III.8 also report its gist).
3. Field `text`. OLD: "It is our earliest surviving example of the claim." NEW: "It is the earliest such claim from our own years." Class: contradicted ranking (and archivist talk). Eusebius, Church History V.24, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml line 31415: "Thereupon Victor, who presided over the church at Rome, immediately attempted to cut off from the common unity the parishes of all Asia"; and VII.5, line 39448 (Stephen "would not commune with them"). The record's own next sentence already grants these, outside our years.
4. Field `text`. OLD: "Rome did not keep it. Athanasius did, the man it had helped." NEW: "Athanasius kept it, the man it had helped." Class: unsupported specific ("Rome did not keep it": no passage tells what Rome kept). Held; see Held claims.
5. Fields `tellable_as` and `use_note.means`. OLD: "the earliest voice we hold of Rome's claim to lead" / "the earliest voice we hold of Rome's primacy claim". NEW: "the earliest voice from our own years of Rome's claim to lead" / "the earliest voice from our own years of Rome's primacy claim". Class: contradicted ranking; passage as change 3.
6. Field `modern_contrast`. OLD: "What the record actually shows is the claim's own earliest surviving assertion". NEW: "What this world tells is the claim's earliest assertion within its own years". Class: contradicted ranking and archivist talk; passage as change 3.
7. Field `absent_detail`. OLD: "The Eusebian party's own letter to Julius (the anti-Nicene faction named for Eusebius of Nicomedia, not Eusebius of Caesarea the historian) - the one he was answering - we cannot give you apart from his answer; their side of the argument is told here only in their opponents' words. And whether the \"custom\" Julius appeals to was as ancient or as settled as he implies is exactly what his correspondents disputed; all we have is the claim, not its acceptance." NEW: "The Eusebian party's own letter to Julius is the one he was answering. That party is named for Eusebius of Nicomedia, not Eusebius of Caesarea the historian. We cannot give you their letter in its own words. Julius answers it, and a later teller, Sozomen, gives its gist. Rome was owed honor as the school of the apostles. The East should not take second place. And Julius had insulted their synod. Whether the \"custom\" Julius appeals to was as old or as settled as he implies is just what they disputed. All we have is the claim, not its acceptance." Class: FALSE LIMIT ("we cannot give you apart from his answer; their side ... only in their opponents' words"). Sozomen III.8, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml lines 31225-31300 (the Eastern bishops "framed a reply to Julius ... They confessed in this epistle, that the Church of Rome was entitled to universal honor, because it was the school of the apostles", line 31265; "the second place in point of honor ought not to be assigned to them"; "expressed their indignation against him for having insulted their Synod and abrogated their decrees", line 31273). Sentences also split for readability (old grade 15.7, new 6.2).
8. `sources`: added `ijc.source.sozomen-he` III.8 (npnf202 lines 31225-31300) and `ijc.source.eusebius-historia-ecclesiastica` V.24 (npnf201 lines 31304-31672, Victor at line 31415), both kind vendored, license public-domain as in their other entries in this world.
9. `use_note.status`: reviewed to provisional.

## Telling changed
None. The telling was read and left as it is.

## Checked and left as it is
- The custom sentence: Apol. c. Ar. 35, cic/texts/npnf204_athanasius-select-works-letters.xml lines 23550-23552 ("Are you ignorant that the custom has been for word to be written first to us, and then for a just decision to be passed from this place").
- Julius expected to accept the eastern decision and wrote back: Apol. c. Ar. 21-22, lines 22900-22990.
- Telling: "Those he wrote to disputed how old and settled that custom was": Apol. c. Ar. 22, line 22980 ("if you are unwilling that such a practice should be adopted in your own case, though it is of ancient standing ... set aside by a few individuals"); Sozomen III.8 (they "assailed his transactions as unjust and discordant with ecclesiastical right").
- "He had not attended their council. He wrote as though his absence were their defect": fair.
- Victor and Stephen asserting Rome's standing: Church History V.24 (line 31415) and VII.5 (line 39448).

## Held claims
- "built in stone" (of Damasus). Searched npnf203 (Jerome De viris, Theodoret), npnf202 (Socrates, Sozomen), the Ammianus file and npnf212. A vendored passage on Damasus's inscriptions would be needed.
- "Rome did not keep it." Same files and npnf204 searched; no passage says what Rome's church kept.

## Confidence
None.

## Removed body (verbatim)
```
Rebuilt from the reviewed legacy Doc_09 story 5
(Story-Chunks/ijcstory005); the custom sentence verified verbatim
(ijc.quote.julius-custom). The narrow Athanasius license (legacy
Registry rows 4/24) holds: this story is about the letter, never a
door into the Athanasian corpus.

The text is written at the register bar: short sentences, everyday words; every claim, name, quote, and reviewed constraint holds.
```

## Not settled
- Dates: "341" in `tellable_as`, `use_note.means`, `use_note.years` and `modern_contrast`; "Victor around 190, Stephen in 256" in `text`; "years later". These rest on editors' chronology.
- The world's opening year (what "our own years" begins from) is taken from the record as it stood; I did not change it.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part8_2026-12-20.md`.

- Finding 1 (blocking), applied as worded. `sources`: the entry `source_id: ijc.source.eusebius-historia-ecclesiastica`, `locus: V.24 (npnf201 lines 31304-31672; Victor of Rome tries to cut off the churches of Asia from communion, line 31415)` taken out. The source record limits this world to Books VIII-X (`records/ijc/source/ijc.source.eusebius-historia-ecclesiastica.md` line 17: "Books VIII-X ... earlier books used only as background"). The corrected ranking ("the earliest such claim from our own years", in `text`, `tellable_as`, `use_note.means`, `modern_contrast`) stays, as the brief's rule (a) directs. The sentence "Victor around 190, Stephen in 256" stood before the pass and is unchanged.
- Finding 4 (non-blocking), applied as worded. `absent_detail` old: "Rome was owed honor as the school of the apostles. The East should not take second place. And Julius had insulted their synod." New: "Their letter granted Rome honor as the school of the apostles. It said the East should not take second place. It said Julius had insulted their synod." Passage: Sozomen III.8, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml lines 31264-31275: "They confessed in this epistle, that the Church of Rome was entitled to universal honor, because it was the school of the apostles"; "the second place in point of honor ought not to be assigned to them"; "expressed their indignation against him for having insulted their Synod". Grade 6.3, FRE 70.6.
- Cross-set: no other review part names this record. Julius shape (claim made in answer to the Eastern bishops' letter) holds: `text` "he wrote back", `absent_detail` "the one he was answering".

### Possible widening for the project lead
- Eusebius, Church History V.24, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml line 31415: Victor of Rome "attempted to cut off from the common unity the parishes of all Asia". And VII.5, line 39448 (Stephen), per the reviewer. Both now registered to the Alexandria world; they would ground "Rome had asserted its standing before this".

### Left for the project lead
- Dates (341, "Victor around 190, Stephen in 256", "years later"); `use_note.years`; `formation_confidence`.
