# Card edits: Novatianism (the church of Novatian and its Cathari communities)

The card is `novatianism.card.json`. A tradition keeps its card fields on the census entry, so the file holds the fields the entry takes: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` and `modernWorks`. Row numbers are those of `Research.md`. The census was not edited. Nine edits are listed, E1 to E9.

## E1. Short description

- Old: "At Rome, the presbyter Novatian led a church that called itself the Katharoi, the pure. It shut out from communion those who had sacrificed to the gods, left their pardon to God, and spread east to Constantinople and Phrygia."
- New: the same words, joined by a semicolon, ending "...Phrygia. Novatianism is the name outsiders gave it."
- Evidence: Eusebius and Nicaea canon 8 give their own name, Cathari, the pure; Athanasius, Augustine and Jerome name them from Novatus or Novatian (R2, R4, R78, R154, R214).

## E2. Sources for the brief (`briefSources`)

- Old: 6 works. New: 25, the six kept (three with wider titles) and these added: the Latin Cyprian (Hartel) and the Latin Novatian; both volumes of Hussey's Greek Socrates; Sozomen; Nicaea, Laodicea and Constantinople canons; the Theodosian laws of Book XVI.5; Ambrose on Repentance; Jerome's Letter 42; Augustine's On Heresies 38 and the Questions 102 with his Homilies on John; Epiphanius; Theodoret; Gregory of Nazianzus; Basil; Siricius; Leo; Athanasius; the Chronographer of 354; the Book of the Popes.
- Evidence: the sources table of the handover; each file exists under `cic/texts/`, and each quotation's file is among them.

## E3. Open questions (`uncertain`)

- Old: 7 items. New: 23.
- Rewritten:
  - Novatus or Novatian: now also gives Cyprian and Jerome's two men and the Roman list (R1, R4, R78-R80, R214-R216).
  - How he was made bishop: now sets Cornelius's three country bishops beside Cyprian's bribery and Socrates's bishops who shared his views, and notes that Novatian's own account is not held (R7-R9).
  - What he taught about the fallen: now adds Theodoret and the anonymous bishop to Eusebius, and Sozomen to Socrates on Acesius (R2, R4, R156, R197).
  - The name: now adds Ambrose, Athanasius and Augustine (R154, R214).
  - Their own words: now "Of the church after him": names the confessors' short letter, written after they had left him, and the words of Acesius, Agelius, Marcian, Sisinnius and Asclepiades as later writers give them.
  - Their faith: adds Sozomen with Socrates on Acesius, "no held source says he signed the creed", and Atticus's remark that they had brought in no innovation.
- Kept as it stood: Novatian's death.
- Added (16): why he broke from Cornelius; which sins they shut out; Trophimus (R191); which of Novatian's writings are held; whose On the Trinity was read; whether they would have united with the catholics; who pulled down the church at Cyzicus (R99, R174, R175); when Agelius's time as bishop began (R114, R177); the synod at Angarum or Sangarus; whether Rome's Novatians kept Easter with the Jewish date; how the presbyter of penitence began; Nicostratus; charges only an opponent makes (R11, R46, R55, R192); why Phrygia and Paphlagonia (R104); wonders and a dream (R91, R140, R178); how long they lasted (R213).

## E4. Quotations (`quotationOriginals`)

- Old: none. New: 5, one for each quotation the brief gives:
  - the knock at the doors: Letter 30, Latin in Hartel's text at 4222-4223, with the English printed beside it;
  - On the Trinity 29, the Spirit keeping the church unspoiled: Latin at 11708-11709, with the English;
  - Acesius at Nicaea: the two spans the brief gives, joined in one entry, in Hussey's Greek (9868-9872), with the English;
  - Constantine's ladder: Greek at 9912-9913, with the English;
  - the Angarum canon: Greek in Hussey's second volume (8685-8686), with the English.
- Printed wording: where the scan sets in a stray mark, the entry gives the print's wording and says so under `uncertain`. For the ladder, the validator reads the scan with its listed faults mended (a footnote mark after Ακέσιε, a stray ao, a stray φ), so the entry prints the mended words. For Acesius, the scan's stray ς and its line of stray marks stand inside the lines cited and are noted on the entry.
- None has a verdict yet. All five are six words or more and await the blind second readings (`tools/list_second_readings.py` lists them). The validator names exactly these five.

## E5. Timeline

- Old: 7 periods, 27 lines. New: 19 periods, 197 lines, in time order, each with its date and a one-line headline, each line with its reference. The 27 old lines stand as they were except the five below.
- Changed old lines:
  - Dionysius to Novatus (Eusebius VI.45): adds his first clause, that if he was led on unwillingly he will prove it by withdrawing willingly.
  - Cyprian, Letter 43: "who had confessed the faith under persecution" now follows the names, with no change of fact.
  - Letter 49, the confessors to Cyprian: adds their words that they took advice, passed over all other matters and left them to God's judgment, and the Latin lines.
  - Macedonius under Constantius (Socrates II.38): old "three churches... forced to take communion... Mantinium" was one line. It is now three: the torture (men forced to take communion, women who refused tortured; Auxanon told Socrates); the catholics going to the Novatians' three churches; the soldiers at Mantinium, with Sozomen IV.21 added. Old: "Macedonius forced those who would not share communion with him to take it." New: the men, after torture, were forced to take communion, and women who would not were tortured (Socrates II.38, lines 9002-9026).
  - Phrygia and Paphlagonia (Socrates IV.28): the old line joined two things. The strict discipline kept to his own day is now one line; the Phrygians seeming more temperate, and Socrates's own guess that this is why they took Novatus's letters, is another, with the note "Socrates's own guess".
- The Phrygia correction: the old line said both Paphlagonians and Phrygians seem more temperate. Socrates says the Phrygians seem more temperate, and that the Paphlagonians and Phrygians are prone to neither vice he names. The new line says so.
- Added from the plan's "to the card" list and the handover, each at its cited lines: Novatian's life before 250 as Cornelius gives it; the Roman clergy's Letter 30 and its rule on the fallen; Cornelius chosen and the three accounts of Novatian's making; envoys going house to house, Maximus at Carthage, the synod at Antioch and the envoys' clamour (R28, R30, R34, R189); Cyprian and Firmilian on baptism; Novatian's writings; the anonymous bishop; Nicaea and Acesius, with the 326 law (Theodosian Code XVI.5.2, given at Spoleto, 25 September); Constantius, Julian, Valens, and Athanasius and Laodicea; Epiphanius, Basil, Gregory, Jerome, Siricius, Ambrose and the books against them (R153, R162, R208-R212); Theodosius, Agelius, Marcian and Angarum; Sisinnius; Chrysanthus, Paul, Atticus and the laws of 413, 423 and 428 (R150-R152); the churches taken at Alexandria and Rome (R132-R134); Donatus of Salacia received with his people in Mauretania, the last held notice (R213); prayer customs, later splits and the notice under Arcadius (R120, R123, R131, R167); Arles and Antioch leaning to Novatian, the creed in Hebrews, Theodoret on chrism (R31, R33, R160, R157); On the Jewish Meats; Sozomen on numbers, Phrygian bishops, the Western Easter, Nicaea's rule on ranks and penance among them (R89, R103, R125, R105, R87, R113); their view of the church as gold among stubble (R57, R58).
- Dates follow `standard/rigor.md`: 250 is "since the departure of Fabian" and the first year of Decius in Jerome's Chronicle; 251 is Cornelius chosen; 325 is Nicaea; 326 is the Spoleto law by its own date; about 384 is the sixth year of Theodosius counted from 379; the laws of 413, 423 and 428 are given by their year only. Lines with no date say "date unknown".
- Corrected against the sources while the lines were written: the Eutychian line gives no place; the Auxanon line says he spoke before he became a presbyter; Siricius's "quos" refers to those who come to him; the Antioch synod is Eusebius VI.46, with Dionysius invited by Helenus, Firmilian and Theoctistus; Sozomen's chapter for Paul and the fire is VIII.24; Socrates also tells Sabbatius's oath, so the card cites Socrates's lines and says both tell it; Sabbatius is a convert from Judaism whom Marcian made a presbyter; the 413 law is cited by its year with no code book number; Paul's font vanishes in a wonder in Socrates's voice; Atticus answers those who would keep them from assemblies in the cities.

## E6. Modern works (`modernWorks`)

- Old: none. New: T. E. Gregory, Vox Populi: Popular Opinion and Violence in the Religious Controversies of the Fifth Century (Ohio State University Press, 1979), with the line "A study of religious violence and dissident congregations in Asia Minor."
- Evidence: the work is named at the entry's Mantinium line in the research, and the line says only what it covers.

## E7. Not found

These claims, on the old entry or in the census leads, have no held source. They stay out of the card.

- That the Novatians "largely declined" Nicaea's terms: no held source says.
- That the last communities faded in the East around the seventh century: no held old source says how long they lasted; the last held notice is Leo receiving Donatus and his people in Mauretania.
- That a Novatian bishop signed Nicaea's creed: no held source says he signed. That he accepted it is held: Sozomen says Acesius told the emperor he agreed with the synod (Church History I.22, npnf202 28065-28070), and Socrates gives him saying the council set down nothing new (I.10, 3692-3697).
- That Novatian was "the first Latin theologian": no held source says so.
- That On the Trinity came down among Tertullian's works: the held sources say only that it was read under other names.
- That the Roman penance system "grew out of" the dispute: Socrates says the office of presbyter of penitence was added when the Novatians separated, and names no city.
- That Nicostratus went to Africa with Novatian's party: Cornelius says only that he and others had already come to Africa.
- The phrase about a hospital, from an older note: no held source.

## E8. Told elsewhere (Connections)

| A piece of the record | Rows | Its one home |
|---|---|---|
| Novatian's own life, ordination, motives, works and death | R6, R7, R8, R12, R13, R36, R77, R106, R184, R186, R196 | novatian |
| The confessors come back to Cornelius | R39, R40, R42, R43, R166, R183 | story: The Confessors Come Back |
| The peasants of Mantinium take up sickles | R100 | story: The Peasants of Mantinium Take Up Sickles |
| The synods of Rome and Carthage in 251 | R5, R32, R162, R185 | councils-of-rome-and-carthage-251 |
| Dionysius's letters to and against Novatian | R35, R38, R188 | dionysius-of-alexandria |
| Cyprian on rebaptism | R47, R48, R50, R193, R194 | cyprian-of-carthage |
| On the Trinity's teaching in depth | R64, R66, R67 | the teaching segment (waiting list: no home yet) |
| Gregory of Nazianzus answers them | R206, R207 | gregory-of-nazianzus |
| Jerome on the sin against the Spirit | R204, R205 | jerome |
| Basil's terms for receiving them | R208, R209, R210 | basil-of-caesarea |
| The fire that spared the Pelargus church, and the yearly thanksgiving | R146 | a story on this entry's card (waiting list: no home yet) |
| The Pelargus church carried back under Julian; Auxanon and Alexander beaten | R94, R96 | a story on this entry's card (waiting list: no home yet) |
| Their later bishops told as people: Sisinnius's learning and dress, Chrysanthus brought back by force, Paul's funeral, Atticus's regard | R127, R128, R135, R136, R147, R148, R168, R170, R171 | story briefs (waiting list: no home yet) |
| Their view of the church as gold among stubble | R57, R58 | the card: on its timeline |

## E9. Entry fields (the census was not edited)

- `longDescription`: the three brief parts, joined by a blank line.
- `briefParts`: "Knock at the doors" (10 paragraphs), "A ladder to heaven" (8), "The council at Angarum" (7).
- `why`, old: "...a Novatianist bishop even attended the Council of Nicaea in 325 and accepted its creed." That he accepted it is held: Socrates says the emperor asked Acesius whether he would agree to the creed and he said the council had set down nothing new (I.10, npnf202 3692-3697), and Sozomen says he answered that he agreed with the synod (I.22, 28065-28070). No held source says he signed. New: "...a Novatianist bishop, Acesius, was called to the Council of Nicaea in 325 and said he agreed with its creed." Its "however much God might" has the same trouble as the old open question: Socrates says Novatian left their pardon to God, and Eusebius says he gave them no hope. The sentence should say the sources differ. Also "spread across the empire for centuries" has no held support past the last held notice in the 5th century.
- `floorNote`, old: "...the Novatianist bishop present at Nicaea accepted the council's creed." New: "...and the Novatianist bishop called to Nicaea, Acesius, said he agreed with the council's creed", on the same evidence as for `why`. "A careful and orthodox statement of Christian doctrine" is a judgment about On the Trinity, which the brief quotes on the rule of truth; it can stay or go as Mark rules.
- `dates` reads "c. 251 to after 438" while `end` is 400. The card's last dated line is 438 (Paul's death) and Socrates writes of Novatian churches in his own day after it. `dates` holds; `end` does not. New `end`: 438, the year of Paul's death (Socrates VII.46, npnf202 21469-21471, 21490-21492), which `dates` already names.

## After the batch review

The brief changed after the card check: "presbyter" became "elder" (1.1.3, 1.8.1, 2.2.5, 2.5.1, 3.1.4), glosses were shortened or reworded (2.3.2, 2.4.3, 2.5.1), 2.5.1 was split in two with its rows widened to npnf202 15894-15914, and 3.1.4 now gives Marcian as "one of their elders". `Card-Handover.md` and `Plan.md` have not changed since the card check, so nothing new is sent to the card.

### Final check

All twelve FIX changes of `Final_Check.md` were already in the card; none was applied now. Each was confirmed by its new text: the five `secondReading` entries; the Acesius span joined with a full stop; "Cyprian argues against their baptism"; "the 370s" for Basil; "around 379 to 381, while Gregory was at Constantinople" (twice); "late 4th century" for Jerome's Letter 42; the last period's new headline, with no `witness`; the Constantinople canon 7 line; Donatus "converted from the Novatians with his people"; "Three are held whole"; "and Sozomen adds that he said he agreed with the synod"; and the evidence for "accepted its creed" in E7 and E9 above.

### Changes

The card's own words that restate the brief now use the brief's word, "elder". Timeline lines that report a writer ("Socrates writes that…") keep the printed English's "presbyter", as every card on the tree does, and are not changed.

1. `shortDescription`
   - Old: "At Rome, the presbyter Novatian led a church that called itself the Katharoi, the pure; ..."
   - New: "At Rome, Novatian, an elder, led a church that called itself the Katharoi, the pure; ..."
   - Evidence: R4 and R1 ("a presbyter of the church at Rome"), R76 ("presbyter of Rome"); the brief's 1.1.3, "Their elder Novatian". Put after the name, so that "the elder Novatian" is not read as a byname. The rest of the field is unchanged.
2. `timeline`, the period "Under Constantius", `witness`
   - Old: "Socrates, who heard much of it from the aged Novatian presbyter Auxanon, with Sozomen as a second witness"
   - New: "Socrates, who heard much of it from the aged Novatian elder Auxanon, with Sozomen as a second witness"
   - Evidence: R93 ("the aged Auxanon, the presbyter in the Novatian church", npnf202 9025-9026), R84 (3855-3857); the brief's 1.8.1 "the aged elder Auxanon" and 2.2.5 "a Novatian elder".
3. `uncertain`, the item on the office of penitence, its opening words
   - Old: "How the presbyter of penitence began."
   - New: "How the elder of penitence began."
   - Evidence: R112 (npnf202 15894-15914, "a presbyter of penitence"); the brief's 2.5.1, "added an elder of penitence". The rest of the item is unchanged.

### Checked and left

- Marcian (timeline, "then a presbyter of the Novatian church", R102, npnf202 12658-12677): in step with the mended 3.1.4, which no longer has him lead their congregations.
- The office of penitence (timeline, Socrates V.19): its reference, npnf202 15886-15914, already covers the widened 15894-15914. "The catholic bishops" holds as Socrates's "the bishops" of the church the Novatians left, as the brief now says. Its "presbyter of penitence" is Socrates's printed term in a line that reports him.
- The open question "Novatus or Novatian": its "Novatus, a presbyter of Cyprian" reports Jerome's Chronicle ("Nouatus presbyter Cypriani", R80) and restates nothing in the brief.
- The twice married (timeline, Nicaea canon 8 and Socrates V.22) and communion: the card's lines give them in their sources' words; the brief's changed glosses are not restated on the card.
- Quotes: the five `modern` renderings are word for word the brief's; the Acesius entry joins the brief's two spans, as before. No quotation's lines changed in the batch review.
- American spelling: no British form found on the card; it has "worshiped".
- Entry fields (E9): `longDescription` is the three parts as they now stand; `briefParts` paragraph counts are unchanged (10, 8, 7), since the 2.5.1 split stays inside its paragraph.
