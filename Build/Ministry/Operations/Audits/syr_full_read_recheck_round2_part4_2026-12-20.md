# syr full-read fix pass: targeted recheck, round 2, part 4

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 saw `db7a083a`. Base of the pass `aeb86dcd`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 8 of 8 round 1 findings fixed; 2 faulty rulings fixed; 0 dates to restore)

## Round 1 items checked

| # | Record | Round 1 item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | syr.force.transmission-ending | description: false limit on Ephrem as deacon | yes | npnf203 lines 41540-41543 (Jerome, De viris 115); Palladius Paradise lines 1289, 1293, 1295 |
| F2 (blocking) | syr.force.transmission-ending | description: Theodoret's report cut | yes | anf09 lines 1914-1923, 1930-1932; npnf201 lines 26439-26441 |
| F3 | syr.force.transmission-ending | manifestations[1]: build code "C5" | yes | anf09 lines 2112-2116 |
| F4 | syr.force.transmission-ending | manifestations[2]: "attested", "this world's" | yes (other words) | record text; date "sixth-century" kept |
| F5 | syr.force.frontier-plural-milieu | manifestations[1]: Bardaisan at the court | yes | Patrologia Syriaca I.2 lines 46662, 46677-46678 |
| F6 | syr.force.raza-inheritance | description: "It" without referent | yes | npnf213 lines 21794-21806 |
| F7 | syr.force.transmission-ending | description: "Soon after" | yes | Chronicle of Edessa line 145; anf09 lines 1914-1919 |
| F8 | syr.force.shapur-persecution | manifestations[1]: unclear "his" | yes | npnf202 lines 29146-29158 |
| Ruling | syr.force.transmission-ending | Theodoret's report must carry what both editors say he did | yes (via F2) | as F2 |
| Ruling | syr.force.transmission-ending | manifestations[2] "attested" is a gate fault | yes (via F4) | as F4 |
| Dates | all six | "Dates to restore": none | n/a; all kept | `git diff aeb86dcd e6f81dc3`: "214", "c. 213", "by 201", "for two centuries", "In the next century", "sixth-century" all stand; synod-410 untouched |

syr.force.diatessaron-adoption and syr.force.synod-410 were not touched in this round (not in `git diff --name-only db7a083a e6f81dc3`); round 1 passed both and their notes say "No change". syr.force.shapur-persecution, unchanged in round 1, was changed in this round for F8.

## Checks on each fix

- F1. New words: "Jerome, in our own years, calls Ephrem a deacon of the church at Edessa. In the next century, Palladius tells more of him. He says Ephrem long lived the quiet life in his cell. He tells too of a dream in which a vine grew out of Ephrem's tongue. Those stories belong to later memory, not to this period." Jerome, npnf203 line 41540: "deacon of the church at Edessa," (exact match). Jerome's own dating, line 41788-41789: "up to the present year, that is, the fourteenth of the Emperor Theodosius". Palladius, Paradise line 1293: "Thus he lived throughout the period of a certain number of years a life of chastity, and stern asceticism, and contemplation" and "he compelled himself to go forth from his cell"; line 1295: "when he was a youth he saw a dream ... wherein a vine grew up out of his tongue". "Reshaped" is gone. "In the next century" is the record's own kept span, not a new date. "Those stories" now covers the cell and the dream only, not the diaconate. Fixed. See finding 1 for the Jerome locus.
- F2. New words: "Later, Theodoret found more than two hundred copies of the harmony held in respect in the churches of his own diocese. He took them away and put the four Gospels in their place." Hogg, anf09 lines 1922-1923: "found more than two hundred copies of the work 'held in respect in the churches'"; McGiffert, npnf201 lines 26439-26441: "he found a great many copies of it in circulation in his diocese, and that ... he replaced it by the four Gospels". "Took them away" is fair synthesis of "replaced", with Hogg's "violent efforts to suppress it" (line 1932) beside it. "Later" is right: Hogg puts Rabbula "a few years earlier" (line 1914). The next sentence now opens "The harmony lives on now", so the pronoun no longer points at the four Gospels. Both editors are named only in the sources loci, not in a spoken field. Fixed.
- F3. "our Gospel harmony, known now through later versions such as the Arabic made from the Syriac". anf09 lines 2114-2116: "The work was translated from Syriac into Arabic". Fixed.
- F4. "the sixth-century legends about Ephrem, told only as what later ages made of him, not as what our years show". No record-talk word remains. With F1 the description's Palladius and this line's sixth-century legends read as two layers. The date stands. Fixed.
- F5. "Bardaisan teaches and argues in Syriac, and is seen at the court of King Abgar; by 201 a church building stands in the city". Patrologia Syriaca I.2, line 46677-46678 (Nau's preface quoting Julius Africanus): "Testatur etiam Iulius Africanus se illum vidisse in aula Abgaris; erat tune Bardesanes solers venator", then Africanus's Greek, scan-damaged, readable as "of Abgar the king". "Is seen at the court" is what the eyewitness says (vidisse, "saw"). No number is given for the king, and "circle" stays out, as round 1 asked. The sentence names neither Nau nor Africanus, so no modern editor is voiced in this emic record; Nau is named only in the locus. The new locus matches lines 46662 ("Bardesanes educatus est in aula regia cum Abgar (IX) fillo Manu") and 46677-46678. Whether an eyewitness quoted in an editor's preface may back a spoken line when the source record covers another work in the volume is still the lead's item; not re-raised. Fixed.
- F6. "We hold that the world itself is woven with real connections that a formed eye can perceive." First person fits this emic record; The Pearl, npnf213 line 21795: "I saw in it mysteries pertaining to the Kingdom; semblances and types of the Majesty". Fixed.
- F7. "After our years, Rabbula became bishop of Edessa. He ruled that the Distinct Gospel be provided and read in all the churches." Chronicle of Edessa line 145: "The year 723, Rabula became bishop in Edessa"; anf09 lines 1918-1919: "in all the churches there be provided and read a copy of the Distinct Gospel". No date is put on the rule itself. Fixed.
- F8. "and a chorepiscopus, Mareabdes, and about two hundred and fifty clergy who died with bishop Dausas". Sozomen II.13, npnf202 lines 29146-29149 lists Dausas among "the names of the bishops"; lines 29156-29158: "and Mareabdes, a chorepiscopus, and about two hundred and fifty of his clergy, who had also been captured by the Persians, suffered with him." The manifestation no longer chooses whose clergy they were. Fixed. See finding 2 for the sources list.

## Extra check: transmission-ending against four records at HEAD

- syr.core.syriac, cautions 9: "Do not add to his life anything beyond what is firmly told of him. ... His deaconate stands firm." The record now gives the diaconate from Jerome in our years and puts only the cell and the dream in later memory. Agrees.
- syr.figure.ephrem: dates.floruit "deacon (Jerome De viris; Palladius; ...)"; body: the famine-relief last year is "told as the church's remembered story". The record's "Those stories belong to later memory" treats Palladius the same way. Agrees.
- syr.story.basil-legend, text: "Jerome and Palladius both call him a deacon of the church at Edessa, with no journey told"; telling: Sozomen "a Greek historian of the next century". The record's "Jerome ... calls Ephrem a deacon of the church at Edessa" and "In the next century, Palladius" agree.
- syr.contested.diatessaron-name, held_against: "Theodoret's confiscation account (420s-430s) ... tells of more than two hundred copies held in respect in the churches, which he replaced with the four Gospels ... Rabbula's canon, a few years earlier, orders the Distinct Gospel read in all the churches". The record's Theodoret sentence and its order (Rabbula, then "Later, Theodoret") agree. Its McGiffert locus (lines 26436-26441) and the contested record's (26437-26443) differ by a line or two; both hold the words. Not a finding.

## Findings

### 1. NON-BLOCKING: syr.force.transmission-ending, sources: the new Jerome locus misses its own line and points at a misprinted date

Words (new entry): "De viris illustribus 115 (Ephraim, deacon of the church at Edessa; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 41541-41544), written up to the fourteenth year of the Emperor Theodosius (preface, line 38785)".

Two points. First, the words the locus names stand on line 41540, outside its range: line 41540 reads "Ephraim ... deacon of the church at Edessa,"; line 41541 begins "composed many works in the Syriac language". Second, line 38785 holds Jerome's words "fourteenth year of the Emperor Theodosius" and, on the same line, the editor's note "<i>Fourteenth year of the Emperor Theodosius.</i> a.d. 492." That year is a misprint: the same editor gives Jerome "Born 331, died 420" (line 41786). A reader who checks the cited line finds a date that would put Jerome's book long after our years. Jerome's own words in chapter 135 give the same dating without the note: lines 41788-41789, "up to the present year, that is, the fourteenth of the Emperor Theodosius". The spoken sentence "Jerome, in our own years" is not wrong; only the locus is weak.

Minimal fix: change the range to "lines 41540-41543" and the dating to "(chapter 135, lines 41788-41789)". If line 38785 stays, add "the editor's note there misprints the year as 492".

### 2. NON-BLOCKING: syr.force.shapur-persecution, sources: two entries for the same Sozomen span

Words: entry one, `syr.source.sozomen-historia-ecclesiastica`, locus "II.9-14"; entry two, the same source_id, locus "II.10-11, II.13 (Symeon slain ... suffering with him; ... lines 29020-29025, 29050-29054 and 29146-29158)". This round edited entry two. The first entry is a bare span that holds all of the second. Other records in this fix round merged such pairs into one entry (for example syr.force.yazdegerd-toleration and syr.force.rival-movements). Both entries are well formed (each has exactly `source_id`, `locus`, `license`), so nothing is wrong; the list is only untidy.

Minimal fix: merge them into one entry: "II.9-14; II.10-11, II.13 (...same words and lines as now...)".

## Notes for the project lead (not findings)

- syr.force.frontier-plural-milieu: the new locus cites Nau, line 46662, who numbers the king of Bardaisan's youth "Abgar (IX) son of Manu (VIII)". manifestations[0] keeps "Abgar IX's execution c. 213", which round 1 left to the lead under the dates rule. Read with Nau's numbering, the two lines would make one man of the king at whose court Africanus saw Bardaisan and the king executed c. 213. The spoken manifestations[1] gives no number, so nothing it says is wrong. The lead's dates ruling on manifestations[0] may want to settle which numbering the world uses.

## Self-consistency read of each changed record

- syr.force.transmission-ending: read whole. Order is Rabbula, Theodoret, the Arabic version, then Jerome and Palladius. The two later layers (Palladius in the next century; the sixth-century legends in manifestations[2]) are now distinct. The name field ("the Poet Legendized") is left for the lead by rule. No "modern", no modern scholar's name, no year after the window in a spoken field.
- syr.force.frontier-plural-milieu: read whole. The description's "the party of Bardaisan" stands on Ephrem's Prose Refutations (locus lines 600-608); the new court line adds to it without clash.
- syr.force.raza-inheritance: read whole. "We hold" fits the emic register and the record's other "our" sentences.
- syr.force.shapur-persecution: read whole. The description's "bishop after bishop was martyred" and the new manifestation agree.

## What was searched

- The round 1 review file, whole; the six notes files' "Round 1 review fixes" sections.
- `git diff --name-only db7a083a e6f81dc3 -- records/syr`; `git diff db7a083a e6f81dc3 -- records/syr/force/`; the six records at HEAD, whole.
- npnf203 lines 38780-38788, 41536-41546, 41784-41792; grep for "fourteenth year of the Emperor" and "deacon of the church at Edessa".
- anf09 lines 1908-1934 and 2104-2118; grep for "Distinct Gospel", "two hundred copies", "violent efforts", "Syriac into Arabic".
- npnf201 lines 26432-26443; grep for "replaced it by the four" and "circulation in his diocese".
- Chronicle of Edessa line 145; Palladius Paradise lines 1285-1297.
- Patrologia Syriaca I.2 lines 46655-46685; grep for "Bardesanes educatus" and "Testatur etiam Iulius"; `syr.source.aphrahat-demonstrations-parisot` for the file name (line 59).
- npnf213 lines 21794-21808; npnf202 lines 29140-29160.
- syr.core.syriac (cautions), syr.figure.ephrem (dates, body), syr.story.basil-legend (sources, text, telling, absent_detail), syr.contested.diatessaron-name (sources, held_against) at HEAD.
- A YAML parse of the six records' `sources`: keys per entry, exact duplicate entries, repeated source_ids, and that each cited source record exists (all exist; only shapur-persecution repeats a source_id).


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
