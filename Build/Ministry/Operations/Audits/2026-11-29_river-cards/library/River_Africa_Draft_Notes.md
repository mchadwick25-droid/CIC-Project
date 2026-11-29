# River card draft: Africa (lane 4), pilot on the new river-card template

Writer: card writer (Sonnet), 2026-11-29. Draft only; not checked, not committed. Card file: `river-africa.new.layout.json` in this folder. The independent checker should read every line below against its file and lines.

File short forms in the tables: **E** = `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`; other files are written out. Line numbers are the file's own lines. A quote is shown as the fragments the card rests on, copied from the file with tags and editor's notes removed (a scan's misprints are kept as printed). Every fragment was machine-checked to occur inside the stated lines, with tags and notes removed and line-end hyphens joined. That check tests words, not authorship: the independent check found that lines 7698-7759 of the Theodoret file are Theodoret, not Rufinus. The lines changed after that check were machine-checked again, 2026-11-29.

## 1. What was built

- **Timeline:** 15 periods, 49 lines. Old-source lines: 39. Lines resting on a modern historian: 6 (Budge, Butcher; the Audollent line was removed, as he is not on the approved candidates page), all marked Dominant Modern Reconstruction. Lines resting on the Dictionary of African Christian Biography (DACB), a modern reference work: 4, also marked Dominant Modern Reconstruction. Three old-source lines carry Widely Accepted for a date the file only prints in an editor's bracket (Athanasius 328, Belisarius 533, Castanhoso 1543).
- **Most influential:** 9 traditions and 11 people, each on a held source line or a census edge (the cited census edges were re-read in `cic-website/data/world-census.json`: type and confidence match). `the-coptic-monastic-and-sunday-school-revival` was removed (checker finding 22).
- **Reading level** (`engine.m1.profile_readability.grade_profile_text` on every running text of the card together, 2,913 words, after the checker's changes): grade 8.4, names out 5.3, reading ease (names out) 80.0, 12.7 words a sentence, 26% short sentences, longest sentence 33 words (unchanged from before the changes). Result: pass. Below grade 8 with names out is a warning only.

## 2. Schema: fields added and dropped

Matched to the coordinator's site schema: `id, lane, title, dates, datesNote, shortDescription, timeline, influential, legacy, uncertain, briefSources, modernWorks`.

- **Kept from the old `river-africa.layout.json`:** `id`, `lane`, `title`, `dates` (now the whole span), `datesNote`, `shortDescription`, `timeline` (period: `when`, `headline`, `witness`, `lines`; line: `when`, `text`, `reference`, `note`), `uncertain` (list), `briefSources` and `modernWorks` (the old layout's `sources` and `modernWorks`).
- **Added:** `influential` {traditions, people}, each `{id, years, why, reference}`; `confidence` on a timeline line (only where it is not plain old-source Documented: Widely Accepted for an editor-given date, Dominant Modern Reconstruction for a historian or the DACB); `legacy` as a list of strings (the old layout had `legacyAndToday.text` and `carrier`). `witness` stays on a period only where one witness carries it.
- **Dropped, as the page derives them:** `kind`, `directLine` (parent, children, `basisInWords`), `text`, `textNote`, `peopleAndStories`, `howItBegan`, `connections`, `legacyAndToday`, and the old `sources` field. Nothing is hand-written for the direct line, origin record or crossing links. The origin record's own `reason` and `sources` still need the change in section 3 (it is a change to `cft-website/index.html`, which this session did not touch).
- `briefSources` entries for the DACB pages carry the page address inside `title`, because the schema has no `url` key. A river has no brief; the field holds the list of old and reference sources the timeline uses.

## 3. Findings of the earlier Opus check (`/tmp/s2/Check_river-africa.md`) applied here

| Finding | Applied how |
|---|---|
| 1 (P1 `when` "Before the record is clear") | Replaced: period 1 now reads "From the eighth year of Nero to the fourth year of Domitian". |
| 2 (P2 headline "come into view") | Replaced by "Bishop Julian, and the school under Pantaenus and Clement". |
| 3 (P3 `when` "the 230s") | Replaced by "From Severus to the tenth year of Alexander". |
| 4 (P4 `when` "About 247 to the 260s") | Replaced by "Under Bishops Heraclas and Dionysius"; no counted decade is put over the school line. |
| 5 (P5 `when` "later third century") | Replaced by "Before the Great Persecution", Eusebius's own frame. |
| 6 (P6 `when` "to 311") | Replaced by "The Great Persecution, to its ninth year"; 311 is not stated. |
| 7 ("gets the besieged out") | Now "almost all the besieged" (E 42753-42754). |
| 8 ("Its founding is obscure") | Removed everywhere; `uncertain` item 1 uses the checker's wording. |
| 9 ("Whether there was one school") | Replaced by "How the school at Alexandria began", the checker's wording. |
| 10 (legacy "An episode ...") | Replaced by the checker's three plain statements, plus lines for Ethiopia, Nubia, Latin Africa and the African-initiated churches. |
| 11 (`datesNote`) | Rewritten on the checker's wording and extended to the whole river. |
| 12 and 13 (`basisInWords`, `howItBegan.reason`) | Not in the new file (the page builds them). The origin record change below is for the record in `cft-website/index.html`. |
| Flag 1 ("the emperor's decree") | The line now names Decius, as Eusebius's heading does (VI.41.1, E 37805-37806). |
| Flag 2 ("many bishops of Egypt") | Kept as IX.6.2 states it; no names moved from VIII.13.7. |
| Flag 9 (Pamphilus on lane 4) | Both Pamphilus lines and his influential entry are left out; every held line places him at Caesarea. |
| Flag 11, 14 ("died 311", counted person dates) | No counted year is stated for Peter or Dionysius; the lines use Eusebius's own reckoning. |

**Second check (`/tmp/s2/Check_river-africa.new.md`):** its 33 findings were applied word for word to the card; each is listed in `Applied_river-africa.md` in this folder. Its 26 flags are for Mark and are not acted on. The lines they changed are re-evidenced in section 4 below.

**Origin-record replacement (for `cft-website/index.html`, `RIVER_ORIGINS`, record `lane` 4, field `reason`), exactly as the checker gives it:** "The church at Alexandria grew from the first churches. They say, Eusebius writes, that Mark was the first sent to Egypt and first set up churches in Alexandria. Eusebius writes that Annianus succeeded Mark in charge of the church there in the eighth year of Nero. He names the bishops after Annianus, but until the reign of Commodus he gives only their names and how long each held office. In the first year of Commodus, Julian became bishop. About that time, Eusebius writes, Pantaenus had charge of the school of the faithful in Alexandria." Its sources are the four objects the checker lists (E 13780-13795; E 16611-16617 and six more ranges; E 28467-28479; E 28488-28539). I re-opened E 11849-11853, 13780-13795, 16611-16617, 28467-28479 and 28537-28539 and they hold (see the table below). Not re-opened: the six other bishop-list ranges (E 16976-16979, 20879-20880, 21132-21142, 21282-21289, 22346-22361, 24390-24393); the checker's table stands for them.

## 4. Timeline: every line, its source and its date

"Date" says how the shown date is reached. Plain old-source dates are the source's own reckoning. Anything counted is shown in the card's note.


### Period 1: From Mark to the fourth year of Domitian / Mark, Annianus and the first bishops of Alexandria

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | date unknown | They say, Eusebius writes, that Mark was the first sent to Egypt. He preached the Gospel he had... | E | 11849-11853 | "they say that this Mark was the first that was sent to Egypt" ... "he proclaimed the Gospel which he had written, and first established churches in Alexandria" | Documented (old source) |
| 2 | in the eighth year of Nero, about 62 | Annianus succeeds Mark the evangelist in charge of the church of Alexandria, Eusebius writes.... | E | 13780-13795 | "Nero was in the eighth year of his reign" ... "succeeded Mark the evangelist in the administration of the parish of Alexandria" | Documented (old source) |
| 3 | in the fourth year of Domitian, about 85 | Annianus, the first bishop of Alexandria, dies after 22 years in office. Abilius takes his plac... | E | 16611-16617 | "fourth year of Domitian" ... "the first bishop of the parish of Alexandria, died after holding office twenty-two years, and was succeeded by Abilius" | Documented (old source) |

### Period 2: From the first year of Commodus, about 180 / Bishop Julian, and the school under Pantaenus and Clement

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 4 | in the first year of Commodus, about 180 | Julian becomes bishop of the churches of Alexandria, after Agrippinus, who held the office for ... | E | 28467-28479 | "In his first year Julian" ... "became bishop of the Alexandrian churches" ... "had held the office for twelve years" | Documented (old source) |
| 5 | about that time | Pantaenus, a man of great learning, has charge of the school of the faithful in Alexandria. Eus... | E | 28537-28539 | "had charge of the school of the faithful in Alexandria" | Documented (old source) |
|  |  |  | E | 28488 | "About that time, Pantænus" |  |
|  |  |  | E | 28561-28563 | "A school of sacred learning, which continues to our day, was established there in ancient times" |  |
| 6 | date unknown | Clement succeeds Pantaenus in charge of the instruction in Alexandria. The boy Origen is one of... | E | 33040-33044 | "having succeeded Pantænus" ... "had charge at that time of the catechetical instruction in Alexandria" | Documented (old source) |
|  |  |  | E | 33079-33080 | "was one of his pupils" |  |

### Period 3: From Severus to the tenth year of Alexander / Origen, from a martyr's son to the head of the school

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 7 | in the reign of Severus | A persecution reaches Alexandria. Leonides, father of Origen, is beheaded while his son is stil... | E | 32395-32462 | "When Severus began to persecute the churches" ... "especially the case in Alexandria" ... "who was beheaded while his son was still young" | Documented (old source) |
| 8 | in his eighteenth year | Origen takes charge of the school of instruction in the faith.... | E | 32732-32733 | "He was in his eighteenth year when he took charge of the catechetical school" | Documented (old source) |
| 9 | in the tenth year of Alexander | Origen moves from Alexandria to Caesarea and leaves the school to Heraclas.... | E | 36113-36117 | "during the reign of Alexander" | Documented (old source) |
|  |  |  | E | 36326-36334 | "tenth year of the above-mentioned reign" ... "Origen removed from Alexandria to" ... "leaving the charge of the catechetical school in that city to Heraclas" |  |

### Period 4: Under Bishops Heraclas and Dionysius / Dionysius leads the church through persecution and plague

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 10 | date unknown | Dionysius, one of Origen's pupils, follows Heraclas in charge of the school.... | E | 36552-36559 | "was succeeded in the charge of the catechetical school by Dionysius" ... "who had also been one of Origen's pupils" | Documented (old source) |
| 11 | in the third year of Philip | Heraclas dies, and Dionysius becomes bishop of the churches of Alexandria.... | E | 37060-37081 | "In the third year of this emperor, Heraclas" ... "and Dionysius" ... "received the episcopate of the churches of Alexandria" | Documented (old source) |
| 12 | a year before the emperor's decree | Eusebius tells of the martyrs of Alexandria under Decius. Dionysius writes that the persecution... | E | 37800-37810 | "under Decius" ... "The persecution among us did not begin with the royal decree" ... "preceded it an entire year" | Documented (old source) |
| 13 | date unknown | After war and famine, a plague follows. Dionysius writes that most of the Christians nursed the... | E | 41026-41028 | "a pestilential disease followed the war" | Documented (old source) |
|  |  |  | E | 41065-41091 | "visited the sick fearlessly" ... "died with them" |  |

### Period 5: Before the Great Persecution / Anatolius leads the church's people out of a siege

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 14 | date unknown | In the siege of the Pyrucheium quarter of Alexandria, Anatolius gets almost all the besieged ou... | E | 42696-42767 | "the siege of the Pyrucheium" ... "he saved almost all the besieged" ... "those belonging to the church" ... "came after the aforesaid war from Alexandria to that city" | Documented (old source) |

### Period 6: The Great Persecution, to its ninth year / Bishop Peter beheaded, and the Melitian split

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 15 | date unknown | Peter becomes bishop of Alexandria after Theonas had held the office for nineteen years.... | E | 43214-43215 | "After Theonas had held the office for nineteen years, Peter" | Documented (old source) |
| 16 | in the persecution | Socrates, writing later, says Peter deposed Melitius, bishop of a city in Egypt, for denying th... | `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` | 2405-2417 | "Melitius, bishop of one of the cities in Egypt" ... "he had denied the faith and sacrificed, was deposed" ... "became the leader of the heresy of those who are to this day called from him Melitians throughout Egypt" | Documented (old source) |
| 17 | in the ninth year of the persecution | Peter, bishop of Alexandria, is seized without warning and beheaded, as if by order of Maximinu... | E | 47990-47999 | "as if by command of Maximinus" ... "beheaded" ... "many other bishops of Egypt suffered the same fate" | Documented (old source) |
|  |  |  | E | 43266-43267 | "beheaded in the ninth year of the persecution" |  |

### Period 7: From Nicaea in 325 to Chalcedon in 451 / Athanasius and Cyril, the desert monks, and a bishop for Aksum

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 18 | 325 | The Council of Nicaea rules that the old customs of Egypt, Libya and Pentapolis hold, and that ... | `cic/texts/npnf214_seven-ecumenical-councils.xml` | 2285 | "a.d. 325" | Documented (old source) |
|  |  |  | `cic/texts/npnf214_seven-ecumenical-councils.xml` | 3404-3409 | "Let the ancient customs in Egypt, Libya and Pentapolis prevail, that the Bishop of Alexandria have jurisdiction in all these" |  |
| 19 | 325 | Socrates writes that the council takes Melitius back into communion. He keeps the rank of bisho... | `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` | 3262-3270 | "they readmitted the heresiarch Melitius into communion, suffering him to retain his episcopal rank, but divesting him of all authority to act as a bishop" | Documented (old source) |
| 20 | 328 | Athanasius is chosen bishop of Alexandria, on the eighth of June.... | `cic/texts/npnf204_athanasius-select-works-letters.xml` | 2239-2247 | "on the eighth of June Athanasius was chosen bishop in his stead" | Widely Accepted |
|  |  |  | `cic/texts/npnf204_athanasius-select-works-letters.xml` | 61057-61066 | "placing the accession of Ath. at June 8, 328" |  |
| 21 | date unknown | Athanasius tells how Antony hears the Gospel read in church and takes it as spoken to him. He l... | `cic/texts/npnf204_athanasius-select-works-letters.xml` | 31243-31258 | "he entered the church" ... "If thou wouldest be perfect, go and sell that thou hast and give to the poor" ... "went out immediately from the church, and gave the possessions of his forefathers to the villagers" ... "he gave it to the poor" ... "the passage had been read on his account" | Documented (old source) |
| 22 | date unknown | Palladius writes that at Tabennisi in the Thebaid, an angel tells Pachomius to gather the young... | `cic/texts/palladius_lausiac-history_clarke1918.txt` | 399 | "is a place, so-called, in the Thebaid" ... "collect all the young monks and dwell with them" | Documented (old source) |
|  |  |  | `cic/texts/palladius_lausiac-history_clarke1918.txt` | 405 | "amounting to 7000 men" |  |
| 23 | date unknown | Theodoret, writing later, tells how Frumentius, a young man taken captive, reaches Alexandria. Athanasius makes h... | `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` | 7698, 7716-7759 | "Conversion of the Indians" (7698) ... "The name of the one was" ... "Frumentius" ... "proceeded to Alexandria" ... "he conferred upon him the episcopal dignity, and sent him to the spiritual culture of that nation" | Documented (old source) |
| 24 | in the reign of Constantius | Athanasius writes to the emperor Constantius that letters have gone to the princes of Auxumis. ... | `cic/texts/npnf204_athanasius-select-works-letters.xml` | 35995-36005 | "letters had been written to the Princes of Auxumis" ... "Bishop of Auxumis, should be brought from thence" | Documented (old source) |
| 25 | 431 | At Ephesus, the acts describe Cyril of Alexandria as holding the place of Celestine, bishop of ... | `cic/texts/npnf214_seven-ecumenical-councils.xml` | 15315 | "a.d. 431" | Documented (old source) |
|  |  |  | `cic/texts/npnf214_seven-ecumenical-councils.xml` | 17323-17327 | "Cyril is described as having" ... "the place of the most holy and sacred Archbishop of the Roman Church" |  |
|  |  |  | `cic/texts/npnf214_seven-ecumenical-councils.xml` | 17655-17659 | "Let Nestorius know that he is deprived of all episcopal dignity" |  |
| 26 | 451 | At Chalcedon, Dioscorus of Alexandria is summoned again and does not come. Sentence is given ag... | `cic/texts/npnf214_seven-ecumenical-councils.xml` | 18942 | "a.d. 451" | Documented (old source) |
|  |  |  | `cic/texts/npnf214_seven-ecumenical-councils.xml` | 20049-20062 | "Dioscorus was again summoned and, as he did not come, sentence was given against him" ... "hath stripped him of the episcopate" |  |

### Period 8: From 457 to the time of Justinian and Theodora / Alexandria chooses its own bishop, a Christian king in Aksum, and missions to Nubia

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 27 | in 457, when Marcian dies | Evagrius writes that after Marcian's death the people of Alexandria choose Timothy, called the ... | `cic/texts/evagrius-scholasticus_ecclesiastical-history_walford1846.txt` | 3586-3660 | "elect him their bishop, though Proterius was still alive" ... "Timotheus, surnamed" ... "despatch Proterius" ... "Proterius was not killed by the populace, but by one of the soldiers" | Documented (old source) |
| 28 | at the start of Justin's reign, from 518 | Cosmas writes that Elesbaan, king of the Axomites, is preparing an expedition against the Homer... | `cic/texts/cosmas-indicopleustes_christian-topography_mccrindle1897.txt` | 4069-4074 | "at the beginning of the reign of the Roman Emperor Justinus" ... "Elesbaan, who was then King of the Axomites" ... "preparing to start on an expedition against the Homerites" | Documented (old source) |
|  |  |  | `cic/texts/procopius_wars-1-2-persian_dewing1914.txt` | 2586-2596 | "who was a Christian and a most devoted adherent of this faith" ... "set up in his stead a Christian king" |  |
| 29 | between 527 and 548, while Justinian and Theodora both live | John of Ephesus writes that the empress Theodora sends Julian, a priest opposed to the Council of Chalcedon, to the Nobadae. The e... | `cic/texts/john-of-ephesus_ecclesiastical-history-part3_paynesmith1860.txt` | 12755-12830 | "the late queen Theodora" ... "victorious king Justinian" ... "a blessed man named Julian" ... "opposed to the council of Chalcedon" (12776-12777) ... "plant among them the name of the synod" (12798-12799) | Documented (old source) |
|  |  |  | `cic/texts/john-of-ephesus_ecclesiastical-history-part3_paynesmith1860.txt` | 12917-12926 | "The honourable present which the king of the Romans has sent us we accept" ... "But his faith we will not accept" ... "we shall walk after the example of pope Theodosius" ... "was driven away by him and expelled from his church" (12923-12926) |  |

### Period 9: From 533, under Justinian / Latin Africa under Byzantium, and the Three Chapters

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 30 | 15 September 533 | Belisarius enters Carthage, Procopius writes, and seats himself on the throne of the Vandal kin... | `cic/texts/procopius_wars-3-4-vandalic_dewing1916.txt` | 2125-2144 | "he entered Carthage" ... "Sept. 15, 533" ... "seated himself on Gelimer's throne" | Widely Accepted |
| 31 | in the twelfth year after the consulship of Basilius, about 551 to 553 | Victor of Tunnuna writes that Reparatus, archbishop of Carthage, is sent into exile at Euchaida... | `cic/texts/chronica-minora-2_marcellinus-victor-tunnunensis-biclaro-isidore-mgh-aa-11-lat_mommsen1894.txt` | 18886, 19031-19032, 19036, 19042-19043, 19066-19072 | "ANNO SECVNDO" (18886) ... "antistites cunctos praefata tria capitula damnare compellit" (19031-19032) ... "ANNO VfflL" (19036) ... "Theodora Augusta" ... "vitam prodigiose finivit" (19042-19043) ... "POST CONSVLATVM BASILI" ... "Reparatus archiepiscopus" ... "exilio relegatur" ... "memoratorum capitulorum" | Documented (old source) |

### Period 10: From the Arab conquest, 639 to 642, to the Bakt treaty / Arab rule begins, and Nubia makes a treaty

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 33 | during the conquest, 639 to 642 | The chronicle of John of Nikiu says the Muslim army enters Nakius and puts to the sword all it ... | `cic/texts/john-nikiu_chronicle_charles1916.txt` | 11348-11351 | "finding no soldiers" ... "put to the sword all whom they found in the streets and in the churches" ... "men, women, and infants" ... "and they showed mercy to none" | Documented (old source) |
| 34 | after the fall of Alexandria, about 641 | The History of the Patriarchs says 'Amr, the Arab commander, lets Benjamin come before him. 'Am... | `cic/texts/severus-al-muqaffa_history-patriarchs-coptic-church-v1_evetts1904.txt` | 44459-44460 | "When Amr took full possession of the city of Alexandria" | Documented (old source) |
|  |  |  | `cic/texts/severus-al-muqaffa_history-patriarchs-coptic-church-v1_evetts1904.txt` | 44678-44690 | "Resume the government" ... "administer their affairs" |  |
| 35 | 652 | Budge, in History of Ethiopia, Nubia and Abyssinia, summarizes: in 652 the Arab general 'Abd Al... | `cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | 6439-6470 | "captured the Fortress of Babylon in Egypt on the 9th of April" ... "In 652" ... "crushed the rebellion of the Nubians" ... "made peace with him on the understanding that he paid annually the Bakt" ... "The Bakt was paid regularly by the Nubians for a period of 600 years" | Dominant Modern Reconstruction |

### Period 11: From King Lalibela's time to 1527 / Ethiopia's rock churches and new kings, and the end of Christian Nubia

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 36 | seen in 1520 to 1527 | Francisco Alvares, a Portuguese priest, describes churches cut out of the rock in Ethiopia, amo... | `cic/texts/alvares_narrative-of-the-portuguese-embassy-to-abyssinia_stanley1881.txt` | 6069-6085 | "churches entirely excavated in the rock, very well hewn" ... "Golgotha, Bethlehem" ... "This Lalibela, they say, was a King in this same country" ... "This King ordered these edifices to be made" | Documented (old source) |
| 37 | 1270 | Budge summarizes: the line of kings said to come from Solomon and the Queen of Sheba is restore... | `cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | 9080-9094 | "not restored until about 300 years later" ... "a number of Coptic monks from Egypt came to Abyssinia" ... "devoted themselves under the kings of the Solomonic line to the restoration of the decayed Church of Abyssinia" | Dominant Modern Reconstruction |
| 38 | 1275 to 1517 | Budge summarizes: the Arabs annex Nubia in 1275. Fighting goes on between 1311 and 1412. The Ch... | `cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | 6523-6531 | "In 1275 the Arabs annexed Nubia" | Dominant Modern Reconstruction |
|  |  |  | `cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | 6552-6559 | "Between 1311 and 1412 fighting went on between the Arabs and the Nubians" ... "until 1517, when Selim conquered Egypt" ... "the Awlad Kenz were the rulers of Nubia" |  |
|  |  |  | `cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | 6561-6563 | "The Christian kingdom of Nubia came to an end partly through internal dissensions" |  |

### Period 12: From before 1543 to the reign of Fasiladas / War and the Jesuits in Ethiopia

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 39 | before 1543 | Budge summarizes: Muhammad Gragn invades Ethiopia, burns churches and books, and kills monks an... | `cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | 9167-9182 | "The churches were destroyed and burnt" ... "entered into negotiations with the king of Portugal, who sent a body of Portuguese troops to assist them" | Dominant Modern Reconstruction |
| 40 | 1543 | Castanhoso, a Portuguese soldier, tells of the battle in which the Ethiopian king and the Portu... | `cic/texts/castanhoso_portuguese-expedition-to-abyssinia_whiteway1902.txt` | 262-264 | "the Preste and the King of Zeila fought a battle" ... "the Moors were defeated and the King slain" | Widely Accepted |
| 41 | 1626 and after | Budge summarizes: King Susneyos breaks with the church of Alexandria and takes the Catholic fai... | `cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt` | 9197-9214 | "severed his connection with the Church of Alexandria, and in 1626 formally embraced Catholicism" ... "Fasiladas, who promptly restored the old connection between the Abyssinians and the Church of Alexandria" ... "A violent persecution of the Jesuits then broke out" | Dominant Modern Reconstruction |

### Period 13: From 1666 to 1670 / Kongo: a Capuchin friar finds the adults already baptized

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 42 | between 1666 and 1670 | Dionigi Carli, a Capuchin friar in Kongo, writes that a headman sends word to bring the childre... | `cic/texts/carli_viaggio-nel-regno-del-congo-ita_guattini1671.txt` | 2940-2960 | "che portino li loro figli" ... "a battezzare" ... "tutti battezzati" ... "Ngamga" ... "Regno del Congo" | Documented (old source) |
|  |  |  | `cic/texts/carli_viaggio-nel-regno-del-congo-ita_guattini1671.txt` | 255-262 | "1666" ... "1670" |  |

### Period 14: From 1818 to 1886 / Martyrs in Madagascar and Uganda, and a lay council in Egypt

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 43 | 1818 | The London Missionary Society begins its work in Madagascar.... | `cic/texts/freeman-johns_narrative-of-the-persecution-of-the-christians-in-madagascar_1840.txt` | 298-300 | "Outline of the Operations of the London Missionary Society in Madagascar, from their commencement in 1818" | Documented (old source) |
| 44 | 1835 to 1837 | The queen issues edicts to suppress Christianity in 1835. In 1837 Rasalama is speared to death,... | `cic/texts/freeman-johns_narrative-of-the-persecution-of-the-christians-in-madagascar_1840.txt` | 305-307 | "Edict for the suppression of Christianity in February, 1835" | Documented (old source) |
|  |  |  | `cic/texts/freeman-johns_narrative-of-the-persecution-of-the-christians-in-madagascar_1840.txt` | 316-318 | "martyrdom of Rasalama in 1837" |  |
|  |  |  | `cic/texts/freeman-johns_narrative-of-the-persecution-of-the-christians-in-madagascar_1840.txt` | 7562-7566 | "was speared to death" |  |
|  |  |  | `cic/texts/freeman-johns_narrative-of-the-persecution-of-the-christians-in-madagascar_1840.txt` | 7599-7602 | "proto-martyr of Madagascar" |  |
| 45 | 1875 | Butcher writes that educated Copts draw up a scheme for a council of clergy and laymen in each ... | `cic/texts/butcher_story-of-the-church-of-egypt-v2_1897.txt` | 16262-16308 | "educated Coptic laity" ... "drew up a scheme for the institution of a council in every diocese" ... "composed of two houses, one clerical and the other lay" ... "the present Patriarch, Cyril V., was elected in 1875" | Dominant Modern Reconstruction |
| 46 | 1886 | Ashe, a missionary who lived in Uganda, writes that Walukaga and some thirty other Christians a... | `cic/texts/ashe_chronicles-of-uganda_1895.txt` | 2966-2985 | "Walukaga and some thirty other Christians were brought forth to" ... "die. A vast heap of firewood" ... "This was the crowning deed of blood in the persecution" ... "from that hour it steadily grew and spread" | Documented (old source) |
|  |  |  | `cic/texts/ashe_chronicles-of-uganda_1895.txt` | 2972 | "The Crowning Deed of Blood [1886" |  |

### Period 15: From 1921 to 1946 / African-founded churches, an African bishop, and a tie back to Alexandria

| # | Date shown | Card text (short) | Source file | Lines | Quote the line rests on | Level |
|---|---|---|---|---|---|---|
| 47 | 1921 | The Dictionary of African Christian Biography says Simon Kimbangu's ministry lasts from April t... | `DACB page, kimbangu-simon.txt` (saved text of the dacb.org page, opened 2026-11-29) | whole page | "His ministry lasted from April to September 1921" ... "on October 3 sentenced to death" ... "the death sentence was commuted" | Dominant Modern Reconstruction |
| 48 | the 1930s | The Dictionary of African Christian Biography says Joseph Babalola led a revival in the 1930s i... | `DACB page, babalola-joseph.txt` (saved text of the dacb.org page, opened 2026-11-29) | whole page | "During the 1930s he led a revival, which swept parts of Yorubaland, known as the Aladura movement" | Dominant Modern Reconstruction |
| 49 | 29 October 1939 | The Dictionary of African Christian Biography says that Joseph Kiwanuka, named Vicar Apostolic of Masaka in Uganda, is consecrated bishop by Pope Pius XII... | `DACB page, kiwanuka-joseph.txt` (saved text of the dacb.org page, opened 2026-11-29) | whole page | "appointment as Vicar Apostolic of Masaka" ... "first native African to be ordained a Catholic bishop in modern times" ... "consecrated bishop in St. Peter's Basilica, Rome, by Pope Pius XII on October 29, 1939" | Dominant Modern Reconstruction |
| 50 | 1946 | The Dictionary of African Christian Biography says that Reuben Spartas, who leads a church in Uganda that wants to be Orthodox, visits Alexandria. The ... | `DACB page, spartas-reuben.txt` (saved text of the dacb.org page, opened 2026-11-29) | whole page | "in 1946, that Spartas was able to visit Alexandria and was appointed Patriarchal trustee of the Uganda Church" | Dominant Modern Reconstruction |

### Date notes

- Annianus and Abilius: Nero's accession in 54 and Domitian's in 81 are Widely Accepted; the years "about 62" and "about 85" are those reigns' eighth and fourth years counted, as the card's note says (the NPNF editor prints 62 and 85 in the same lines).
- Julian: Commodus took power in 180. The editor's bracket in E 28469 gives March 180. The card says "about 180".
- The decree line: Eusebius gives no year. The card uses his own phrase, "a year before the emperor's decree".
- Nicaea, Ephesus and Chalcedon: the years 325, 431 and 451 are the headings of the councils in the NPNF volume (`npnf214`, lines 2285, 15315, 18942), Widely Accepted.
- Athanasius 328: the file's own reckoning is in the editor's prolegomena (lines 2239-2247: Alexander died April 17, 328; Athanasius chosen June 8) and in the editor's note on the Historia Acephala's forty years (lines 61057-61066). It rests on the old Festal Index and the annalist, as the editor reports. Level: Widely Accepted. The card says so in its note.
- Evagrius, 457 (Timothy): Evagrius says Marcian died, "having reigned only seven years" and does not give the year in the lines read. 457 for Marcian's death is Widely Accepted and the card's `when` says so with the event.
- Cosmas, "start of Justin's reign, from 518": Cosmas's own words are "at the beginning of the reign of the Roman Emperor Justinus" (lines 4070-4072). That Justin began in 518 is Widely Accepted. The editor of the translation (lines 4121-4123) reckons 525 for the visit and 530 for the expedition; the card does not use those.
- John of Ephesus, "between 527 and 548": the lines name both Justinian and Theodora as alive and acting (12755-12830). Justinian's accession (527) and Theodora's death (548) are Widely Accepted. This is a range worked out from those two facts, as the date rule allows.
- Procopius, 533: the date "Sept. 15, 533 A.D." is the Loeb translator's bracket in line 2135. Level: Widely Accepted.
- Victor of Tunnuna: the line is dated by the chronicle's own heading "post consulatum Basili ... anno XII" (the scan prints "XIL", line 19066). Basilius's consulship in 541 is Widely Accepted. The checker recounted: in the edition's own run the twelfth year falls about 552 (the page's year column prints 552 against "anno XIL", after line 19066), and Victor puts Theodora's death, which fell in 548, in his ninth year (19036, 19042-19043; the heading there reads "ANNO VIIII"), which would set his twelfth about 551. The card therefore gives "about 551 to 553" and states both clues in its note. Line 19031-19032 (Justinian presses every bishop to condemn the Three Chapters) carries the gloss in the line text.
- John of Nikiu and the History of the Patriarchs: no year in the lines. Both are placed by the conquest of Egypt, 639 to 642 (Widely Accepted). Benjamin's return "about 641" follows the fall of Alexandria in 641, Widely Accepted; the History's own line (44459-44460) says only that 'Amr "took full possession of the city of Alexandria".
- Alvares: the title of the translation gives his stay as 1520 to 1527 (in the file's title header); his own work gives no year for the rock churches.
- Castanhoso, 1543: the file's title says 1541 to 1543. The year 1543 for the battle in which the King of Zeila is slain is Widely Accepted; the lines read give the battle but no year.
- Madagascar: 1818, 1835 and 1837 are in the chapter headings of Freeman and Johns (file lines 298-300, 305-307, 316-318).
- Uganda 1886: the year is the running page heading "The Crowning Deed of Blood [1886" at line 2972. The page before it (line 2966-2967) carries the first half of the sentence.
- Budge's years (652, 1270, 1275, 1311, 1412, 1517, 1626) are his own. They are given as his, at Dominant Modern Reconstruction.
- Budge page numbers: in this scan the page number is printed at the foot of each page and the next running head follows it. So lines 6439-6448 are p. 103 and 6455-6492 p. 104; 6523-6531 p. 105 and 6552-6563 p. 106; 9080-9094 p. 154; 9167-9182 p. 155; 9197-9201 p. 155 and 9205-9214 p. 156. The checker should confirm this reading against the scan's page images if wanted.
- Butcher: running heads at lines 16259 and 16302 give pp. 403 and 404. Ashe: running head at line 2972 gives p. 82; lines 2966-2967 are on p. 81.

## 5. Most influential: each entry and what it rests on

Rule used: outline option A. An entry stands only where a held source line says it, or a census edge with its confidence says it. Reasons not backed that way were cut. The census edges and their levels were re-read in the census file (all matched).

| Kind | Id | Years shown | Why (card) | Rests on |
|---|---|---|---|---|
| Tradition | `alexandria-catechetical` | from about 180, in Commodus's first year | Pantaenus, Clement and Origen taught in its school at Alexandria. The tree records that it influenced the churches of the Greek East, Palestine, Cappadocia, Milan, Aquileia and Jerome's circle. | Eusebius, Church History V.10.1 and VI.6 (see the timeline). Census edges from alexandria-catechetical, type influenced: anatolian-church-third-century, palestinian-church-pre-constantinian, cappadocian-nicene-pastoral-monastic-tradition, ambrosian-milan-standalone, hieronymian-ascetic-literary (all Documented); aquileian-christianity (Widely Accepted). |
| Tradition | `desert-monasticism` | date unknown; told by Athanasius, bishop from 328, and by Palladius | Athanasius tells how Antony left his land for the desert, and Palladius tells of the Pachomian monasteries. The tree records that desert monasticism influenced Latin, Greek and Palestinian monks. | Athanasius, Life of Antony 2-3 and Palladius, Lausiac History 32 (see the timeline). Census edges from desert-monasticism, type influenced: hieronymian-ascetic-literary, gallic-monastic-ascetic-christianity, palestinian-ascetic-monasticism-early, chalcedonian-monasticism-judean-desert-and-gaza, the-kollyvades-and-greek-renewal (all Documented); early-benedictine-italian-monasticism (Widely Accepted). |
| Tradition | `cyrilline-miaphysite-egyptian-christianity` | from 328 to the Arab conquest, 639 to 642 | This is the church of Athanasius and Cyril, and after 451 the line that most Egyptians kept. The tree records that it broke with the emperor's church and kept contact with the Syriac Orthodox. Theodoret tells that Athanasius made Frumentius a bishop, and Athanasius names him bishop of Auxumis. The tree records the church of Alexandria as giving Aksum its first bishop. | Theodoret, Ecclesiastical History I.22; Athanasius, Apology to Constantius 31; Evagrius, Ecclesiastical History II.8 (see the timeline). Census edge cyrilline-miaphysite-egyptian-christianity to aksumite-christianity-conversion-era, gave rise to (Documented). Census edges from cyrilline-miaphysite-egyptian-christianity: imperial-juridical-christianity, broke with (Documented); syriac-orthodox-west-syriac-christianity, in contact with (Documented). Census edge byzantine-imperial-church-justinianic to cyrilline-miaphysite-egyptian-christianity, broke with (Documented). |
| Tradition | `aksumite-christianity-conversion-era` | in Athanasius's time and the reign of Constantius, between 328 and 361 | Theodoret tells that Athanasius made Frumentius a bishop, and Athanasius names him bishop of Auxumis. The tree records that this church grew from the church of Alexandria and continued as the later church of Aksum. | Theodoret, Ecclesiastical History I.22; Athanasius, Apology to Constantius 31 (see the timeline). Census edges cyrilline-miaphysite-egyptian-christianity to aksumite-christianity-conversion-era, gave rise to (Documented); aksumite-christianity-conversion-era to aksumite-christianity, continued as (Documented). |
| Tradition | `nubian-christianity` | between 527 and 548, while Justinian and Theodora both live | Two missions from Constantinople reach Nubia in the time of Justinian and Theodora, hers opposed to the Council of Chalcedon and his for it. The Nobadae's king accepts the emperor's gifts and turns down the emperor's faith. | John of Ephesus, Ecclesiastical History III.IV.6-7 (see the timeline). Census edge byzantine-imperial-church-justinianic to nubian-christianity, in contact with (Documented). |
| Tradition | `latin-africa-under-byzantium` | from 533 | After Belisarius takes Carthage, the African bishops are pressed over the Three Chapters, and Reparatus of Carthage is exiled. The tree records that its bishops argued against the emperors' church. | Procopius, Vandalic War III.20; Victor of Tunnuna, Chronicle (see the timeline). Census edges from latin-africa-under-byzantium, type argued against: byzantine-imperial-church-justinianic, byzantine-imperial-church-heraclian-iconoclast (both Documented); type in contact with: roman-church-gregorian (Documented). |
| Tradition | `ethiopian-christianity-gragn-to-fasilides` | from before 1543 to the reign of Fasiladas | Budge describes Gragn's invasion, the Portuguese help, the Jesuit mission, and the return to the old tie with Alexandria under Fasiladas. | Castanhoso; Budge (see the timeline). Census edge ethiopian-christianity-gragn-to-fasilides to the-society-of-jesus, broke with (Documented); the-society-of-jesus to ethiopian-christianity-gragn-to-fasilides, argued against (Documented). |
| Tradition | `east-african-christianity-uganda-martyrs` | 1886 | Ashe records the burning of Walukaga and some thirty other Christians in 1886. The tree records that the East African Revival grew out of this church. | Ashe, Chronicles of Uganda, pp. 81-82 (see the timeline). Census edge east-african-christianity-uganda-martyrs to the-east-african-revival-balokole, gave rise to (Dominant Modern Reconstruction). |
| Tradition | `african-initiated-churches-harrist-aladura-zioni` | 1921 and the 1930s | Kimbangu's ministry in 1921 and Babalola's revival in the 1930s began churches led by Africans. The tree records that this family gave rise to Global South Pentecostal Christianity. | Dictionary of African Christian Biography, 'Kimbangu, Simon' and 'Babalola, Joseph' (see the timeline). Census edges from african-initiated-churches-harrist-aladura-zioni: global-south-pentecostal-christianity, gave rise to (Widely Accepted); the-ecumenical-movement-and-the-wcc, member of (Widely Accepted). |
| Person | `clement-of-alexandria` | in the years after Pantaenus, date unknown | Eusebius writes that he succeeded Pantaenus at the head of the instruction in Alexandria, and that Origen was his pupil. | Eusebius, Church History VI.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 33040-33044, 33079-33080 |
| Person | `origen` | from his eighteenth year to the tenth year of Alexander | Eusebius writes that he took charge of the school at eighteen and that Dionysius, later bishop of Alexandria, was his pupil. | Eusebius, Church History VI.3.3, VI.29.4, VI.35, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 32732-32733, 36552-36559, 37060-37081 |
| Person | `dionysius-of-alexandria` | from the third year of Philip | Eusebius writes that he became bishop in the third year of Philip. He led the church through the persecution that began before the decree, and through the plague. | Eusebius, Church History VI.35, VI.41.1, VII.22, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 37060-37081, 37805-37809, 41026-41091 |
| Person | `athanasius-of-alexandria` | bishop from 328 | He is chosen bishop in 328. Theodoret writes that he made Frumentius a bishop, and Athanasius himself names Frumentius bishop of Auxumis. He wrote the Life of Antony. | Athanasius, Prolegomena and Life of Antony, cic/texts/npnf204_athanasius-select-works-letters.xml lines 2239-2247, 31241-31258; Theodoret, Ecclesiastical History I.22, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml lines 7698, 7716-7759; Athanasius, Apology to Constantius 31, cic/texts/npnf204_athanasius-select-works-letters.xml lines 35995-36005 |
| Person | `antony-the-great` | date unknown | Athanasius tells how Antony gave up his land after hearing the Gospel read. The tree places him in desert monasticism, which it records as an influence on Latin, Greek and Palestinian monks. | Athanasius, Life of Antony 2-3, cic/texts/npnf204_athanasius-select-works-letters.xml lines 31241-31258. Census edges from desert-monasticism, type influenced (Documented), as listed above. |
| Person | `pachomius` | date unknown | Palladius writes that an angel told him to gather the young monks under a rule, and that the monasteries of the rule held 7,000 men. | Palladius, Lausiac History 32, cic/texts/palladius_lausiac-history_clarke1918.txt lines 399, 405 |
| Person | `frumentius` | between 328 and 361 | Theodoret writes that Athanasius made him a bishop and sent him back to the land where he had been held captive. Athanasius names him bishop of Auxumis. | Theodoret, Ecclesiastical History I.22, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml lines 7698, 7716-7759; Athanasius, Apology to Constantius 31, cic/texts/npnf204_athanasius-select-works-letters.xml lines 35995-36005 |
| Person | `cyril-of-alexandria` | 431 | The acts of Ephesus describe him as holding the place of Celestine, bishop of Rome, when the council deprives Nestorius. | Council of Ephesus, acts, cic/texts/npnf214_seven-ecumenical-councils.xml lines 17323-17327, 17655-17659 |
| Person | `dioscorus-of-alexandria` | 451 | The council of Chalcedon sentences him. The tree records that the Egyptian church which broke with the council holds that he kept the faith of Cyril. | Council of Chalcedon, acts, cic/texts/npnf214_seven-ecumenical-councils.xml lines 20049-20062. Census entry cyrilline-miaphysite-egyptian-christianity, long description |
| Person | `timothy-aelurus` | 457 | Evagrius writes that the people of Alexandria chose him as bishop after Marcian's death, while Proterius was alive. | Evagrius Scholasticus, Ecclesiastical History II.8, cic/texts/evagrius-scholasticus_ecclesiastical-history_walford1846.txt lines 3586-3660 |
| Person | `benjamin-i-of-alexandria` | about 641 | The History of the Patriarchs says 'Amr told him to resume the government of his churches after Alexandria fell. | History of the Patriarchs, Benjamin I, cic/texts/severus-al-muqaffa_history-patriarchs-coptic-church-v1_evetts1904.txt lines 44678-44690 |

Entries considered and left out because no held line or census edge with a confidence backs a statement of influence (the checker's finding 22 added `the-coptic-monastic-and-sunday-school-revival`: being the census carrier is not a statement that it mattered, and the legacy line already names it as the carrier): Pamphilus of Caesarea (every held line places him at Caesarea); Melitian Schism (the census edge from `imperial-juridical-christianity` is 'argued against' the Melitians, which says nothing about their influence, and the Melitians left no heir); the Kongo and Antonian entries, Malagasy, Cyril IV, and the Ethiopian and Eritrean 20th-century entries (no held old source read; census text alone does not give a link with a confidence level for influence); Origen's and Clement's census-level influence beyond the Eusebius lines (the census gives it for the tradition, which is listed).

## 6. Modern historians and reference works used, and how each page was read

- **E. A. Wallis Budge, *A History of Ethiopia, Nubia and Abyssinia*, vol. 1 (1928).** Held in the Library (`cic/texts/budge_history-of-ethiopia-nubia-and-abyssinia-v1_1928.txt`). Public domain. Read as text at the lines in the timeline table, with the scan's page markers read as described above. Kind: outside expert (an Egyptologist, not a church insider); no inside voice for Nubia or Ethiopia is public domain and readable. Used for six lines (652, 1270 and the Coptic monks, 1275 to 1517, the invasion of Gragn, 1626). Budge writes from Arab and Ethiopian chronicles and takes some legend as fact in the Zagwe pages (e.g. lines 12343-12420, Queen Judith); those pages are not used.
- **E. L. Butcher, *The Story of the Church of Egypt*, vol. 2 (1897).** Held. Public domain. Read at lines 16195-16372. Kind: outside expert, an Anglican writing for English readers; Fortescue (below) calls the book unreliable, and the card uses it for one point (the lay council and Cyril V in 1875). Butcher also writes that Cyril IV was removed by poison (line 16244-16245); the census says his death is argued, and the card does not repeat Butcher's claim.
- **Auguste Audollent, *Carthage romaine* (1901).** Held (French), but he is not on the approved candidates page for Africa, so no line or source on the card rests on him (checker finding 6; the line and the `briefSources` entry were removed).
- **DACB entries** (Kimbangu, Babalola, Kiwanuka, Spartas). Opened at dacb.org on 2026-11-29; plain text saved in the session's scratch folder (not the repo). Kind: reference works by modern scholars (Lipschutz and Rasmussen for Kimbangu and Babalola, reproduced from the 1986 Dictionary of African Historical Biography; Shorter for Kiwanuka; Hayes for Spartas). Used for short credited paraphrases and two short quotations, no mass text. The Kiwanuka and Spartas lines now open with the Dictionary's name, so the account is the Dictionary's and not the narrator's. Licence: the site footer says CC BY 4.0; the census names the DACB as CC BY-NC 4.0. The project is non-commercial, so both allow the use. The two entries reproduced from the 1986 book are in copyright with the publisher; the card quotes them in a few words only.
- **Opened and read but not used for any line:** A. J. Butler, *The Ancient Coptic Churches of Egypt* (1884) and *The Arab Conquest of Egypt* (1902) fetched from archive.org (ids `ancientcopticchu01butl`, `arabconquestofe00butl`); Henri Leclercq, *L'Afrique chretienne*, tome 1 (1904), id `lafriquechrtie00lecl`; Adrian Fortescue, *The Lesser Eastern Churches* (1913), id `lessereasternchu00fortuoft`. I read only the table of contents and the Coptic chapter (VII) of Fortescue. I did not use Fortescue for any line: he writes from a Catholic view and calls the Coptic faith a heresy (p. 214), which would make him a critic of the river's church, and the rule says critics are not used. Butler and Leclercq were fetched and not read beyond their chapter lists; Butler's account of Egypt up to the conquest would suit a later pass. They are listed in further reading only, for their coverage.
- **In copyright, not opened, not quoted, not page-cited:** Atiya (1968), Taddesse Tamrat (1972), el-Masri, Isichei (1995), Hastings (1994), Sundkler and Steed (2000), Davis (2004), Swanson (2010), Welsby (2002), Binns (2017). They are named in `modernWorks` with one line on what each covers, taken from the census's own listing of them (for Atiya, Isichei, Davis and Welsby from their well-known titles; I did not open them). The checker should confirm the titles and years: I could not check any of these ten against a library record here.

**Historians for whom the sources do not exist here.** No inside voice for the churches of Africa is public domain: Atiya, Taddesse Tamrat, el-Masri and Isichei are in copyright. The Coptic Encyclopedia (Claremont) was not tried (no page address was found in the time available). The card therefore leans on the old sources for dated points and on outside experts for the sweep, which is thinnest for Nubia, Ethiopia from the 1700s, the Coptic Church from 1000 on, and the 20th century.

## 7. Claims left out because no readable source supports them

- Kongo, other than the one Carli line: the Antonian movement (Kimpa Vita, 1704 to 1706) rests on da Gallo's relation, which is not held (not found among the held files by name). Held and not read for a verified line: Cavazzi (1687), Merolla (1692), Lopes and Pigafetta (1881) and Bentley (1900). Thornton (1998) is in copyright and was not opened.
- Cyril IV (1854 to 1861), his schools and press; the lay communal council of 1874: the census entry cites sources not held. Butcher, held and approved, also covers Cyril IV (file lines 16030-16034, 16071-16077: the girls' and boys' school in Cairo, "that movement of reform from within"); this pass read only his 1875 lines (16195-16372) for the card, and a Cyril IV line is not drafted.
- Boru Meda (1878), Tewodros and Menelik, Adwa (1896): held sources exist (Gobat 1834, Bruce 1790, Menelik's chronicle in French 1930, Blanc 1868) but I did not read them for a line in the time available.
- The Coptic Church under the Ottomans (Volney, Lane, the archons): the census names these; Volney is held (vol. 2 only) and not read for a line. Butcher vol. 2 also has a chapter "The Ottoman Conquest" (contents line 131, p. 228; text from line 9095), held and approved, not read for a line.
- The Ethiopian church's autocephaly (1929 first bishops, 1959 patriarch), the Italian occupation, the Derg: census text only; no held source.
- Habib Girgis, the Sunday-school movement, Kyrillos VI, Matthew the Poor, Shenouda III: census text only.
- Pre-533 Latin Africa (Tertullian, Cyprian, Augustine, Donatists, Vandal kings): on the Latin West river on the tree, so not on this card. Victor of Vita (census lane Africa) is held in Latin and English but no line was verified. The Conference of Carthage in 411, Victor of Vita and Fulgentius of Ruspe sit on this river on the tree; the card says so in `uncertain` and has no dated line for them.
- Antony, Pachomius and Evagrius's dates (census 251-356, c. 292-348, c. 345-399): the card says "date unknown" because the lines read give none.
- The Nine Saints, the Garima Gospels, Ezana's coins and inscription: the Ezana inscription is held in German (`ezana_deutsche-aksum-expedition-bd4...`) but was not read.
- Merkurios the 'New Constantine' (697), the Faras cathedral (707), and the Nubian paintings: census text and Abu Salih are held; no line was verified.
- The Baqt text itself (Budge refers to his *Egyptian Sudan*, not held). Only Budge's summary is used.
- Council of Ephesus 449 and Timothy Aelurus's own writings (held in German and Syriac): not read.
- The Coptic Encyclopedia articles (Claremont): not opened.

## 8. Open questions

- Is Budge acceptable as the sweep voice for Nubia and Ethiopia? He is an outsider, and for Zagwe times he repeats legend. The card uses him only for his dated summary lines. Mark may prefer to wait for an inside or Library-confirmed voice (the change order's own open items name 'no inside Nubian voice').
- Whether the DACB lines should be marked Dominant Modern Reconstruction (done here, as they are modern accounts) or Widely Accepted for the plain dates (1921, 1939, 1946).
- Whether to keep Latin Africa under Byzantium on this card at all, given that Latin Africa before 533 sits on the Latin West river on the tree.
- Butcher is partly used where Fortescue calls him of 'no value at all' (p. 215): the checker may judge the one Butcher line (1875) too thin to keep.
- The origin record change (section 3) and the 'Africa' river's common label in `cft-website/index.html` ('Coptic, Ethiopian and other African churches') leave out Nubia and Latin Africa; the card's short description names them.
- The Victor of Tunnuna year, "about 551 to 553", is the range the checker's recount gives (section 4, date notes); the clues give no single year.
- A second pass for the missing centuries (1700 to 1900, 1950 to today) would need the Library to vendor or open: Cavazzi and Carli, Thornton, Bruce, Gobat (held), Menelik's chronicle (held), Butler 1902, and an Ethiopian church history in public domain.

## 9. Reading-level estimate

Run on the card's running text (short description, dates note, period headlines, line text and notes, influence reasons, legacy, uncertain: 2,913 words, after the checker's changes): grade 8.4, names out 5.3, reading ease with names out 80.0, 12.7 words a sentence, 26% short sentences, longest sentence 33 words. The 33-word sentence is in the card before the changes too. Result: pass. American spelling throughout, except inside quoted wording. No "world" appears on the card.

## 10. Things I could not verify

- Bibliographic details of the ten in-copyright works in `modernWorks` (see section 6).
- Budge's page numbers rest on how I read the scan's page markers (section 4).
- The DACB pages are web pages; they may change. Text saved from them on 2026-11-29 is in the session scratch folder, not in the repo.
- Everything under section 7.
- The ccel XML of the NPNF volumes holds the editors' notes; a few fragments span a note. The machine check removed tags but not notes, so a fragment that sits across a note was chosen only where the printed text reads on without a break; the checker should re-read E 13780-13795 and E 28467-28479 first, which are the most broken by notes.
