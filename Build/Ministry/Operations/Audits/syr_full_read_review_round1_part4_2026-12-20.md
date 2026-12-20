# syr full-read fix pass: independent review, round 1, part 4

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.

VERDICT: REVISE (2 blocking, 6 non-blocking; 0 dates to restore; 5 changed records reviewed; 1 unchanged record read a second time)

## Records changed in this pass

| Record | Sentences changed | Result |
|---|---|---|
| syr.force.diatessaron-adoption | description rewritten (4 sentences); manifestations[0] rewritten, [1] removed; sources | Pass |
| syr.force.frontier-plural-milieu | description sentences 5-7; manifestations[1]; sources | Pass with non-blocking (finding 5) |
| syr.force.raza-inheritance | description sentences 1, 3, 4; manifestations[2]; sources | Pass with non-blocking (finding 6) |
| syr.force.synod-410 | manifestations[2]; sources | Pass |
| syr.force.transmission-ending | description (8 sentences); manifestations[0] and [1]; sources | REVISE (findings 1 and 2 blocking; 3, 4, 7 non-blocking) |

Front matter, all five: no confidence value changed (diffs show none). Bodies are empty in all five. No force record in this world carries a `use_note` (searched `records/syr/force/*.md`), before or after this pass, so the `use_note` checks do not apply. Every `source_id` the five records now cite has a source record under `records/syr/source/`.

## Findings

### 1. BLOCKING: syr.force.transmission-ending, description: false limit on Ephrem as deacon

Words: "In the next century, later tellers reshaped Ephrem's memory. A teller of that century shows him as the deacon of Edessa who long lived the quiet life in his cell. He tells too of a dream in which a vine grew out of Ephrem's tongue. That picture belongs to later memory, not to this period."

The "picture" includes "the deacon of Edessa". A text from inside our years already gives that. Jerome, De viris illustribus 115, written before 410, in `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 41536-41544: "Ephraim, deacon of the church at Edessa, composed many works in the Syriac language". This world has a source record for it: `syr.source.jerome-de-viris` ("Independent late-4th-century attestation of Ephrem's diaconate"). The world core says the same: `syr.core.syriac`, cautions 9: "His deaconate stands firm." `syr.figure.ephrem` (dates.floruit) and `syr.story.basil-legend` also rest Ephrem's diaconate on Jerome. So the closing limit is false for part of the picture it covers, and the rewrite now contradicts three records in this world.

The fixer tested the limit only against Ephrem's own works ("searched Ephrem's own vendored works ... for cell, monk, solitary and choir"); Jerome was not searched for "deacon".

A smaller point in the same sentences: Palladius wrote about 420 (`syr.source.palladius-lausiac-history`: "written c. 420, within living memory of Ephrem's death"). "Reshaped" says he distorted Ephrem's memory. No vendored text shows that his cell and famine account is a distortion.

Minimal fix: "Jerome, in our own years, calls Ephrem a deacon of the church at Edessa. Soon after our years, Palladius tells more of him. He says Ephrem long lived the quiet life in his cell. He tells too of a dream in which a vine grew out of Ephrem's tongue. Those stories belong to later memory, not to this period." Add `syr.source.jerome-de-viris` to sources (locus: De viris 115, npnf203 lines 41536-41544).

### 2. BLOCKING: syr.force.transmission-ending, description: Theodoret's report cut so that it reads the wrong way

Words: "Later, Theodoret still found more than two hundred copies of the harmony held in respect in the churches."

The sentence is used to show the harmony stayed in church use (notes, Change 4: "the one vendored passage on later church use shows it still in use"). But both vendored reports of the same Theodoret passage tell of suppression:
- Hogg, `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml`, lines 1920-1923 and 1932: "But obviously these men were trying to suppress traditional practice ... Theodoret (loc. cit.) found more than two hundred copies of the work 'held in respect in the churches'" and "in time it fell under the condemnation of some at least of the church leaders, who made violent efforts to suppress it".
- McGiffert, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 26436-26441: "Theodoret (Hær. Fab. I. 20) informs us that he found a great many copies of it in circulation in his diocese, and that, finding that it omitted the account of our Lord's birth, he replaced it by the four Gospels".

So "in the churches" were the churches of Theodoret's own diocese, and he took the copies away and put the four Gospels in their place. Leaving that out makes the sentence say the opposite of its source. It also clashes with `syr.contested.diatessaron-name` (held_against): "Theodoret's confiscation account ... tells of more than two hundred copies held in respect in the churches, which he replaced with the four Gospels; as reported, it attests suppression".

The same passage also bears on the fixer's class for the old sentence "The harmony, read for two centuries, gave way to the four separate Gospels." The notes call it "contradicted". It is not contradicted: McGiffert's report of Theodoret shows the four Gospels replacing it, in one diocese, after our years. The old sentence's fault was timing and reach ("at the close of the period", everywhere), not the replacement itself.

Minimal fix: "Later, Theodoret found more than two hundred copies of the harmony held in respect in the churches of his own diocese. He took them away and put the four Gospels in their place." Keep both editors' report lines in the harmony source locus (add npnf201 lines 26436-26441, or cite `syr.source.eusebius-historia-ecclesiastica` with McGiffert's note named as the editor's report).

### 3. NON-BLOCKING: syr.force.transmission-ending, manifestations[1]: build code in a spoken field

Words (added in this pass): "C5's own text, the harmony, known now through later versions such as the Arabic made from the Syriac".

"C5" is an internal build label (the removed body used it: "Seed of C5"). It means nothing to a participant. The rest is supported by the Borgian heading, anf09 lines 2112-2116: "The work was translated from Syriac into Arabic by the excellent and learned priest Abu'l Faraj 'Abdulla ibn-at-Tayyib".

Minimal fix: "our Gospel harmony, known now through later versions such as the Arabic made from the Syriac".

### 4. NON-BLOCKING: syr.force.transmission-ending, manifestations[2]: record-talk word, and a clash with the description

Words (unchanged, in a record whose spoken fields changed): "the sixth-century legend layer around Ephrem - excluded from this world's own attested practice, told only as what later ages made of him".

"attested" is on the record-talk list for emic spoken fields; "this world's" is project talk. The fixer saw it ("uses the word 'attested'") and left it. Also, after this pass the description's later teller is Palladius (about 420), while this line still speaks of a sixth-century layer. The two now point at different centuries without saying so.

Minimal fix (keeps the date as the dates rule requires): "the sixth-century legends that grew around Ephrem, kept apart from what our own years show, and told only as what later ages made of him". With finding 1's fix, the description names Palladius, so the two layers read as two.

### 5. NON-BLOCKING: syr.force.frontier-plural-milieu, description and manifestations[1]: over-shrinking on Bardaisan and the king's court

Removed: "Bardaisan's circle at the royal court" (description) and "Bardaisan at Abgar VIII's court" (manifestations[1]). The notes say "rests on editor only ... the Book of Laws names King Abgar's conversion but not a court".

A vendored file named by a source record in this world quotes an ancient eyewitness for the court. `cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt` (named by `syr.source.aphrahat-demonstrations-parisot`), Nau's preface, line 46677-46678: "Testatur etiam Iulius Africanus se illum vidisse in aula Abgaris; erat tune Bardesanes solers venator", followed by Africanus's own Greek, damaged by the scan but readable as "... of Abgar the king, son of Manu" ("“AGyaoou tod Bacrhéws Mayo"). Line 46662 (Nau): "Bardesanes educatus est in aula regia cum Abgar (IX) fillo Manu". This world's `syr.figure.bardaisan` keeps the court in dates.floruit ("Julius Africanus met him there").

So the removal of "Bardaisan ... at the court" was not needed. The removal of "Abgar VIII" was fair: Nau numbers the king IX. The removal of "circle" was fair too: Africanus speaks of Bardaisan himself, not his followers. The record is still true without it, so this is not blocking; it is thinner than its sources allow, and it now disagrees with the figure record on how the court is sourced.

Minimal fix, manifestations[1]: "Bardaisan teaches and argues in Syriac, and is seen at the court of King Abgar; by 201 a church building stands in the city". Add the Patrologia Syriaca locus (Nau's preface, lines 46662 and 46677-46678, Julius Africanus quoted). The project lead may prefer a source record of its own for Nau's Bardaisan preface (see For the project lead).

### 6. NON-BLOCKING: syr.force.raza-inheritance, description: pronoun left without a referent

Words: "Aphrahat in plain prose and Ephrem in song both work this way. It held that the world itself is woven with real connections that a formed eye can perceive."

Before this pass "It" pointed back to "The world" in the sentence the fixer removed ("The world did not adopt poetry for lack of philosophy."). Now "It" has no referent; a listener may take it to mean Ephrem's song or "this way". The claim itself is fair (The Pearl, Hymn I.1-2, `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, lines 21794-21806).

Minimal fix: "We hold that the world itself is woven with real connections that a formed eye can perceive."

### 7. NON-BLOCKING: syr.force.transmission-ending, description: "Soon after" rests on an editor's timing

Words: "The harmony had been read for two centuries. Soon after, Rabbula, bishop of Edessa, ruled that the Distinct Gospel be provided and read in all the churches."

The Chronicle of Edessa, entry 51 (`cic/texts/chronicle-of-edessa_cowper.txt`, line 145), gives "The year 723, Rabula became bishop in Edessa". Hogg gives only "(d. 435)" and "a few years earlier" than Theodoret (anf09 lines 1913-1914). No vendored text dates the rule itself. "Soon after" reads as a date. Rabbula's words match anf09 lines 1914-1919 exactly in substance ("in all the churches there be provided and read a copy of the Distinct Gospel").

Minimal fix: "After our years, Rabbula became bishop of Edessa. He ruled that the Distinct Gospel be provided and read in all the churches."

### 8. NON-BLOCKING: syr.force.shapur-persecution (unchanged), manifestations[1]: one reading of an unclear "his"

Words: "and a chorepiscopus who died with about two hundred and fifty of his clergy".

Sozomen II.13, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 29149-29158: "Isaac, and Dausas. The latter had been made prisoner by the Persians, and brought from a place named Zabdæus. He died about this time in defense of the dogma; and Mareabdes, a chorepiscopus, and about two hundred and fifty of his clergy, who had also been captured by the Persians, suffered with him." The "his" may be Dausas's, the captured bishop whose death the sentence is about. The record picks the chorepiscopus without saying the text is unclear.

Minimal fix: "and a chorepiscopus, Mareabdes, and about two hundred and fifty clergy who died with bishop Dausas".

## Dates to restore

None. The diffs remove or change no AD year or span. Kept as before: "214" and "c. 213" and "by 201" (frontier-plural-milieu), "410" and "about twenty years, some say longer" (synod-410), "for two centuries", "In the next century" and "sixth-century" (transmission-ending). The one removed item near a date is the regnal number "Abgar VIII" (frontier-plural-milieu, manifestations[1]); it is not a year, and Nau's numbering (IX) differs from it, so its removal stands.

## Rulings on the fixers' unsettled items

- syr.force.diatessaron-adoption, source entry `syr.source.aphrahat-select-demonstrations` ("Gospel citations passim") no longer backs any sentence. Not a spoken sentence; policy, to the project lead.
- syr.force.diatessaron-adoption, citation_specificity A and verified-direct. Not a spoken sentence. The kept sentences do have exact loci (Addai line 65; anf09 lines 2106-2112, 2189-2215). No ruling needed.
- syr.force.frontier-plural-milieu, "It was first a client kingdom and was taken over by Rome in 214" and manifestations[0] "Osroene's staged annexation (Abgar IX's execution c. 213; provincialization 214)". Ruling: unsupported by any vendored text, but not contradicted. The Chronicle of Edessa calls Abgar son of Maano "the king" in the year 513 (line 53) and has Lucius Caesar subject the Parthians to the Romans (line 51), which fits the client-kingdom picture. The annexation event and the execution rest on Millar (consultation only). Left under the dates rule; to the project lead.
- syr.force.frontier-plural-milieu, "by 201". Dates rule; left. The event (the church building destroyed by the flood) is supported: Chronicle of Edessa, line 53, "they destroyed the temple of the church of the Christians".
- syr.force.raza-inheritance, the terms raza and shrara. Ruling: fair. The pairing the sentence states is in the vendored Pearl hymns: "I saw in it mysteries pertaining to the Kingdom; semblances and types of the Majesty" and "in its undividedness I saw the Truth which is undivided" (npnf213 lines 21794-21806); "It is by the mystery of truth" (line 21896). The Syriac words are world vocabulary carried by `syr.term.raza-shrara`; whether that may stand on Brock alone is policy for the project lead.
- syr.force.synod-410, "410" and "about twenty years, some say longer". Dates rule; to the project lead. The vacancy itself is supported: Bar Hebraeus, vol. III, lines 2486-2489, "Tum episcopi caput sibi constituere praetermiserunt". The "about twenty years" is the editor's note (lines 2514-2515, "sedem Seleuciensem post illius obitum vacasse, annos circiter viginti", citing the Acts).
- syr.force.synod-410, `syr.source.gedsh` kept beside the Synodicon. Policy; to the project lead.
- syr.force.transmission-ending, Rabbula's rule and Theodoret's report read only inside Hogg's introduction. Ruling: fair to voice, since they are the ancient men's words quoted and attributed to them, not the editor's summary. But Theodoret's report must carry what both editors say he did (finding 2).
- syr.force.transmission-ending, "How far his own part went beyond that rule is disputed." Ruling: fair. The dispute is the subject of `syr.contested.rabbula-peshitta`, which also notes the canon "does not name the Peshitta".
- syr.force.transmission-ending, "for two centuries", "In the next century", "sixth-century". Dates rule; to the project lead. Finding 4 rewords the line without touching the date.
- syr.force.transmission-ending, manifestations[2] "attested". Ruling: gate fault; see finding 4.

## Second read of unchanged records

Only one record was left unchanged in this set: syr.force.shapur-persecution. I read every sentence against its sources.

- "The Persian crown turned on its Christians." Fair: Sozomen II.11, npnf202 lines 29050-29054, "Sapor issued a most cruel edict throughout Persia".
- "Later tellers say Simeon bar Sabbae was put to death with clergy of his church." Supported: Sozomen II.10, lines 29020-29023, "Symeon himself was slain; and Abedechalaas and Anannias, two aged presbyters of his own church ... suffered with him." Attribution to later tellers is right.
- "The year after, they say, the king's edict came against all who confessed Christ, and bishop after bishop was martyred." Supported: lines 29050-29054 ("The following year ... condemning to death all those who should confess themselves to be Christians"); lines 29146-29150, the list of bishops.
- "After Barba'shmin was killed, a later chronicle says, the bishops set no head over themselves for a time. All whom they had set up had been killed." Supported: Bar Hebraeus vol. III, lines 2476-2489 ("occidit ipsos in Ledan ... Turn episcopi caput sibi constituere practermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent", as scanned). "For a time" adds no length.
- "Aphrahat's later Demonstrations are pastoral address into that fear." Fair: Demonstration XXI, npnf213 lines 27428-27430 ("who asks of God that your persecutors should cease from you") and 27988-27993 ("And also in our days these things happened to us ... wherein many confess and are slain").
- "We do not tell the lived interior of the vacancy, and we do not invent it." Limit true: Bar Hebraeus gives only the bare fact; Sozomen II.9-14 does not speak of the vacancy.
- manifestations[0] "(its year is not settled)": true. The editor's note in Bar Hebraeus, lines 2161 and 2203-2207, gives a commemoration "anno Graecorum 655" and Bar Hebraeus's own count to 348, and says other writers disagree; the translator's note to Sozomen II.10 (npnf202 lines 29024-29025) rejects a fixed date. `syr.core.syriac` caution 10 agrees ("341 or about 344").
- manifestations[1]: the names are supported (Barbasymes and others, Sozomen II.13; Milles, II.14 title, line 29162; Shahdost, Bar Hebraeus entry 12, lines 2241-2284). One unclear "his"; see finding 8.
- manifestations[2] and [3]: supported as above.

## For the project lead

- Whether an ancient witness quoted inside a modern editor's preface may back a spoken claim when the file's source record covers another work in the same volume. The case: Julius Africanus on Bardaisan at Abgar's court, quoted by Nau in the Patrologia Syriaca volume whose source record is `syr.source.aphrahat-demonstrations-parisot` (finding 5). A source record for Nau's Bardaisan preface would settle it.
- Rabbula's canon and Theodoret's Haereticarum fabularum compendium I.20 are read in this world only through Hogg (anf09) and McGiffert (npnf201). The fixer suggests source records for them; I agree this would be cleaner.
- Ephrem's commentary on the harmony: every vendored mention is an editor's (npnf213, anf08, anf09, Addai note 62, and Assemani's index, `cic/texts/assemani_bibliotheca-orientalis-tomus1-de-scriptoribus-syris-orthodoxis-lat_1719.txt` line 127989, which has no source record in this world). The fixer's hold on "Ephrem comments on it" stands until the commentary is vendored or the lead rules.
- `syr.source.aphrahat-select-demonstrations` in diatessaron-adoption and `syr.source.gedsh` in synod-410 now back no sentence of their own; keep or drop.
- The dates listed under "Dates to restore" (none removed) and under the rulings wait on the lead's dates ruling.

### For the build thread: same fault elsewhere

None of the fixers' notes in this set names another record with the same fault. I searched `records/syr/` for "gave way", "fell out", "four separate", "Distinct Gospel", "royal court", "at the court", "deacon", "unlettered" and "both empires". Two related items:
- `syr.figure.bardaisan`, dates.floruit: "courtier and philosopher at the court of Abgar VIII 'the Great' (r. 177-212); Julius Africanus met him there (195)". It keeps the court the frontier record dropped; "Abgar VIII" and "195" differ from Nau's numbering (IX) and are not in any vendored line I found. Check its sourcing when that record is read.
- `syr.contested.rabbula-peshitta`, sources locus: summarizes Theodoret only as "found more than two hundred copies held in respect in the churches". It is a locus, not a spoken line, but it repeats the cut that finding 2 fixes.

## What was searched

- Diffs base to HEAD for the five changed records and for syr.force.shapur-persecution (no change). Working-tree copies of all six read whole. All six notes files read.
- Every vendored file named by `records/syr/source/*.md` (addai, anf02, anf08, anf09, Parisot's Aphrahat, Hallock's Aphrahat, Bar Hebraeus vol. III, Chronicle of Edessa, Ephrem's Prose Refutations, Harris's Odes, npnf201, npnf202, npnf203, npnf208, npnf213, both Palladius files, Patrologia Syriaca I.2, Chabot's Synodicon) for "Diatessaron" (count per file, and every line in addai, anf08, Prose Refutations, Patrologia Syriaca and npnf213).
- The same files for Bardaisan or Bardesanes together with Abgar, court, king, palace or Edessa; then Nau's preface, Patrologia Syriaca lines 46640-46720 and 48235-48610.
- npnf203 for Ephrem with deacon or Edessa (Jerome, De viris 115); npnf203 and npnf213 for Harmonius, unlearned, unlettered and simple; npnf202 Sozomen III.16; npnf203 Theodoret IV.26.
- anf09 lines 1785-1800, 1885-1950, 2098-2118, 2185-2220; npnf201 lines 26424-26445, 26523-26535, 26630-26642; Chronicle of Edessa lines 45-55 and 145; Addai lines 63-65, 219-221, 255.
- Chabot's Synodicon lines 16075-16095 and 17155-17195, and lines 16095-17200 for Occident, canons and Nicée.
- npnf213 lines 14036-14042, 20876-20882, 21794-21816, 21894-21897, 27418-27432, 27639-27648, 27986-27994; Palladius Paradise lines 1287-1296; Lausiac History line 471.
- npnf202 lines 29015-29026, 29046-29056, 29144-29164; Bar Hebraeus vol. III lines 2150-2210, 2225-2290, 2385-2392, 2474-2520.
- Spoken fields (name to matrix_cell) of all six records for source, record, survives, reach us, evidence, attested, documented, preserved, modern, scholar, world and build codes.
- `records/syr/` for use_note in force records (none), for the related claims listed above, and for the existence of every cited source_id.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
