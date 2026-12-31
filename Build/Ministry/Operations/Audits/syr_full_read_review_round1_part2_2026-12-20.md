# syr full-read fix pass: independent review, round 1, part 2

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.

VERDICT: REVISE (2 blocking, 5 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| syr.dw.cost-distance | 6 (text 4, positions 1, means 1) plus 3 source entries | Changes hold. "Lighter" is fair (Sozomen II.14-15). Two non-blocking findings (3, 4). |
| syr.dw.doubt | 1 (text) plus 1 source entry | The new sentence holds. One blocking finding in `use_note.means`, which the fixer read and kept (finding 2). |
| syr.dw.reading | 3 (text, positions, means) plus 1 source entry | Changes hold. One non-blocking finding (5). |
| syr.dw.remains | 4 (text, positions, tensions, means) | Removal of the Nisibis baptistery is warranted. One blocking finding in the rewritten `means` (finding 1), one non-blocking (6). |
| syr.dw.was-jesus-god | 3 (text 2, positions 1) plus 2 source entries | All changes hold. No finding. |

Front matter on all five: no confidence mark changed; `use_note.status` is provisional on all five (cost-distance was provisional at base); body empty on all five; each `means` is one sentence; `not_for` has two to three lines; no record-talk word in `text`, `positions` or `use_note.means` (the spoken fields per `engine/m1/spoken_fields.py`, lines 135-138 and 177-179).

## Findings

### 1. BLOCKING. syr.dw.remains, `use_note.means`: false limit

Words: "We say Edessa's church is known only from a chronicler's line, and that our texts are what we can show."

The fixer rewrote this field and kept the clause. As worded it says the church of Edessa as a whole is known from one line. The Chronicle of Edessa, which has a source record in this world (syr.source.chronicle-of-edessa), tells the church of Edessa in several entries:
- `cic/texts/chronicle-of-edessa_cowper.txt`, line 67: "In the year 624, Conon the bishop laid the foundations of the Church of Edessa; and Sha'ad, the bishop who came after him, built and finished the structure."
- line 75: "The year 639, there was building and enlargement in the church of Edessa."
- line 79: "Abraham became bishop in Edessa, and he built the house (or church) of the Confessors."
- line 101: "The year 681, was built the great Beth-ma'amuditho (House of Baptizing) of Edessa."

The `text` field is exact ("the church the flood destroyed lives only in a chronicler's line"). The rider is not.

Fix: "We say the Edessa church the flood destroyed is known only from one chronicle line, and that our texts are what we can show."

### 2. BLOCKING. syr.dw.doubt, `use_note.means` (and `positions[2]`): false limit a cited text contradicts

Words in `means`: "...and that only prying scrutiny of the Godhead was warned against."
Words in `positions[2]`: "what is warned against is prying dissection of God, not the struggling questioner"

The record cites Aphrahat Demonstration I (syr.source.aphrahat-select-demonstrations). That same demonstration warns against doubt. `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, lines 24960-24972: "If ye believe and doubt not, there is nothing ye shall not be able to do"; "when in respect of his faith he doubted, and began to sink, our Lord called him, thou of little faith"; "Doubt ye not, lest ye sink down in the midst of the world, even as Simon when he doubted began to sink in the midst of the sea."

So "only prying scrutiny ... was warned against" is false. The fixer's notes call `positions` "fair" and do not test the "only". The world's own demonstration record already says the opposite: syr.demo.room-for-doubt, lines 32-34: "They did warn against doubt. The same teacher tells how Simon began to sink when he doubted." The two records now disagree.

Fix, `means`: "We say faith was a building rising over a lifetime, that hard outside questions were answered openly, and that our teachers warned against doubt and against prying scrutiny of the Godhead."
Fix, `positions[2]`: "prying dissection of God was warned against, and so was doubt"
Suggested added `text` sentence, before "We prayed": "Our sage did warn against doubt. He tells how Simon began to sink when he doubted." Add the Dem I locus with lines 24960-24972.

### 3. NON-BLOCKING. syr.dw.cost-distance, `text`: "We sang the same songs and wrote letters to one another."

The sentence follows "Our people were spread across two empires, and what held them together was a shared name and shared practice." Read together, it still says songs and letters crossed the two empires. The fixer removed "traveled the roads" because that crossing "is told nowhere," but the new wording keeps the same reading. Support given: Sozomen III.16 (`npnf202`, lines 32101-32102: "From that period the Syrians sang the odes of Ephraim") speaks of Syrians on the Roman side only. Aphrahat I.1 (`npnf213`, line 24590: "I have received thy letter, my beloved") is one letter from one unnamed person. Neither shows songs or letters passing between the empires.

Fix: "Syrians sang our poet's songs, and our sage wrote his teaching as letters to a brother."

### 4. NON-BLOCKING. syr.dw.cost-distance, `text`: "Our city remembers its own martyrs too, like Habib the deacon in the days of Licinius."

The voice speaks for Edessa and Nisibis. Habib belongs to Edessa (`anf08`, lines 64834-64836: "in the days of Cona, bishop of Edessa, Licinius made a persecution against the Church"; line 64905: "Habib arose and went to Edessa secretly"). "Our city" leaves the city unnamed. The claim is supported; the source record allows Habib "as the city's own remembered martyrs."

Fix: "Edessa remembers its own martyrs too, like Habib the deacon in the days of Licinius."

### 5. NON-BLOCKING. syr.dw.reading, `text`: "Asked whether the Bible was the only authority, we would have found the question strange."

This sentence did not change, but the fixer's new source pulls against it. `cic/texts/addai_doctrine-of-addai.txt`, line 79: "these Books read ye in the churches of Christ, and with these read not any others, as there is not any other in which the truth that ye hold is written, except these books." The record's main point stands: the books are read in church, and `not_for` ("Scripture alone apart from the church") still holds. But a reader who opens line 79 will see a near "these books only" claim. The record would be more honest if it said so.

Fix (add after "Scripture was supreme and everywhere..."): "Our founding story told the church to read these books and no others. But it told the church to read them, together, before the people."

### 6. NON-BLOCKING. syr.dw.remains, `text` and `tensions`: thinner than the vendored texts allow

The record lost its one dated building (correctly; see "What was searched"). But the Chronicle of Edessa dates several Edessa buildings (lines 67, 75, 79, 101, quoted in finding 1). The new `text` says "Of our buildings at Edessa we can show you almost nothing," which is true of what can be shown. It now says nothing of what the chronicle dates. Also, the new `tensions` line repeats `positions[0]` almost word for word.

Fix (add to `text` after the first sentence): "Our city chronicle does date some of them: the church Bishop Conon founded, and the great house of baptism built later."

## Dates to restore

None. No AD year or span changed or left any of the five records in this pass. The removed Nisibis words ("Its own inscription dates it to the years of our bishop and the siege") carried no year and were removed because the whole claim rests on a consultation-only source.

## Rulings on the fixers' unsettled items

- syr.dw.cost-distance, Aphrahat VI.4 source entry with no `text` sentence on it: not a spoken sentence. VI.4 (`npnf213`, lines 25835-25853) says nothing of where the covenant lived, so it neither supports nor harms the `not_for` line. No change needed.
- syr.dw.cost-distance, "lighter" (my own check on the fixer's new comparative): fair. Sozomen II.14 (`npnf202`, lines 29191-29192): "the number of men and women whose names have been ascertained, and who were martyred at this period, have been computed to be sixteen thousand"; II.15 (lines 29206-29207): the Roman emperor "was angry ... when he heard of the sufferings to which the Christians were exposed in Persia." The record also keeps the Roman-side martyrs, so it is not a false limit.
- syr.dw.reading, Doctrine of Addai is legend-tier: fair. It is used only for how the church read Scripture, which its source record licenses ("the community's self-understanding"). See finding 5.
- syr.dw.remains, Nisibis baptistery: policy question; see "For the project lead".
- syr.dw.was-jesus-god, `positions[2]` readability: not a truth question. The content is supported (Pearl Hymn I.4, `npnf213`, lines 21851-21853: "The incense of praise riseth along with the fume of disputation from the tongue ... Prayer and prying [come] from one mouth"). Readability is the build thread's.
- Dates in `years` on all five: policy; unchanged; see "For the project lead".

## Second read of unchanged records

I read all three: syr.dw.failures, syr.dw.jesus, syr.dw.suffering.

- syr.dw.failures: every sentence holds. Ephrem "said all three preached Error": `cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt`, line 1045: "they have decided against themselves that they are preachers of Error"; line 991: "with Bardaisan in the middle, one inquiry is directed against the three of them". Scorn: line 664: "see how like the perverse crabs are to one another". "Face to face": `npnf213`, lines 27420-27421: "It happened one day, that a man, who is called wise amongst the Jews, questioned me". Nine anti-Jewish demonstrations and four on practice: as listed in the locus. "Counts its own writers among the proud": Parisot, Dem XIV.22, `cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt`, line 35808: "Etenim mentes nostras superbia obtenebravit" (pride has darkened our minds); XIV.25, lines 36235-36240 on envy and those who hold power. The year 344 rests on the editor's conversion of year 655 (Parisot line 817); it is outside this pass and stays.
- syr.dw.jesus: every sentence holds. On Our Lord 1, `npnf213`, lines 22299-22310: "departed from [being] with Deity and took up His abode in the Virgin; that by a common manner of birth, though only-begotten, He might become the brother of many"; "Sheol, which receives the departed without distinction"; "our Lord gave His resurrection as a pledge to mortals". Nativity Hymn I, lines 17530-17533: "This is the day that gladdened them, the Prophets, Kings, and Priests, for in it were their words fulfilled ... in Bethlehem". Physician and medicine: lines 22391 ("the Medicine of life flew down from heaven") and 22898 ("He was the physician").
- syr.dw.suffering: one NON-BLOCKING finding (7 below). The roll-call matches Dem XXI.22, `npnf213`, lines 27954-27964, word for word in substance. "Did not claim they had": XXI.7, lines 27604-27606 ("they have been persecuted, even for many years before they were delivered"). "Sometimes spared and sometimes not": fair from the Nisibene Hymns (the city delivered; walls broken; "they rent and spared not, my ornaments").

### 7. NON-BLOCKING. syr.dw.suffering, `text` and `use_note.means`: "He was with it, and he promised it resurrection." / "God's answer was presence and resurrection rather than exemption."

Demonstration XXI, the record's cited answer, gives reward, not resurrection, as the vindication. `npnf213`, lines 27635-27637: "I will instruct thee about the persecuted, that they have received a great reward, while the persecutors have come to scorn and contempt." Resurrection hope is in Aphrahat elsewhere (Dem VIII, line 26841: "have no doubt as to the Resurrection of the dead"), but that demonstration is not in this record's sources and does not tie resurrection to persecution. Fair synthesis across the corpus, but the record should show it.

Fix: add the locus XXI.8 (lines 27635-27637) and Dem VIII (line 26841), or reword the `text` sentence to "He was with it, and it received a great reward. Our sage taught that the dead will rise."

## For the project lead

- Consultation-only sources (syr.dw.remains): the Nisibis baptistery and its inscription rest only on syr.source.kayaalp-nisibis-cathedral. I searched every vendored file the world's source records name and found no edition of the inscription (see below). The removal follows the rule. Whether a consultation-only study may carry an emic sentence is your call. The Kayaalp source entry stays in `sources` and now carries only the `not_for` guard.
- AD years and spans in `years` on all five records rest on standard chronology. They are unchanged, waiting on your ruling.

## For the build thread: same fault elsewhere

- syr.story.jacob-nicaea (changed in this pass, outside my set): `text` "The tradition remembers that Jacob, bishop of Nisibis, was among them"; `telling` "Our tradition holds Jacob to be one voice"; `use_note.means` "Our tradition places Jacob of Nisibis among the bishops at Nicaea in 325". The fixer in syr.dw.was-jesus-god called this exact voicing a fault (a later historian's report voiced as the community's memory) and changed it to "Later tellers say". syr.dw.decides also says "later tellers say". The same event is now told two ways.
- syr.dw.decides, `sources`: cites Theodoret "I.7" for lines 6244-6253. The edition heads that chapter "Chapter VI.—General Council of Nicæa" (`npnf203`, line 6228); syr.dw.was-jesus-god cites I.6 for the same lines.
- syr.demo.room-for-doubt, answer text: "They also warned against taking God apart like a puzzle to be solved." The plural is the fault the was-jesus-god fixer corrected ("Our teachers warned" to "Our poet warned"); only Ephrem gives that warning in the vendored texts.
- syr.dw.doubt, `tensions` (not a spoken field): "the modern inner experience of doubt is not directly attested - the record's questioners are mostly outsiders". Not a gate failure, since `tensions` is not spoken, but it carries "modern", "attested" and "record's" if the field is ever voiced.

## What was searched

- Diffs of all five records between base and HEAD (`git diff`, word-level), and each record read whole at HEAD.
- Every passage the fixer cited, opened at the given lines: Aphrahat XXI.23 (27983-27988), I.1 (24585-24600), I (24955-24975); Martyrdom of Habib (`anf08`, 64820-64910); Sozomen II.9, II.13-15, III.16 (`npnf202`, 28880-28900, 29140-29230, 32075-32105); Ephrem On Admonition and Repentance 7 (`npnf213`, 23920-23942); Pearl Hymn I.2-4 (21830-21860); Theodoret I.6 (`npnf203`, 6226-6272); Doctrine of Addai (lines 65, 79); Chronicle of Edessa (lines 50-110, 286-292).
- Nisibis baptistery or inscription: "baptister", "Volog", "inscription" in the Doctrine of Addai, `anf08`, `npnf213`, `npnf203`, `npnf202`, the Chronicle of Edessa, Bar Hebraeus, the Synodicon Orientale and Palladius (Budge). No vendored edition of the inscription. Nisibene Hymns (`npnf213`, lines 13699-17503) for "built", "font", "baptis", "temple": no Nisibis baptistery.
- "Doubt" across `npnf213` from line 13600: no writer's own inner crisis of doubt (confirms the fixer's narrower limit), but Aphrahat I's warning against doubt (lines 24960-24972), which grounds finding 2.
- Scrutiny warnings outside Ephrem: Aphrahat in `npnf213` and the Odes of Solomon (Harris) for "scrutin", "pry", "search out", "sufficient", "interpret": none. The fixer's singular "our poet" holds.
- Other building dates at Edessa: Chronicle of Edessa entries 8-33.
- Roman-side persecution across `records/syr`: "Diocletian", "Licinius", "Habib", "Roman side", "quieter".
- Nicaea telling across `records/syr`: "Nicaea".
- Spoken-field list: `engine/m1/spoken_fields.py`, lines 135-138 and 177-179.
- Parisot Dem XIV sections 2, 10, 13, 21, 22, 25 (lines 33112-36262) for the failures second read; Bar Hebraeus vol. III (lines 2495-2520) for the "about twenty" vacancy count in syr.dw.suffering, which rests on the editor's note citing the Acts and is phrased "by one count" in non-spoken and `not_for` fields only.

Not checked: the Parisot Syriac text itself (I read the Latin facing translation only).


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
