# Research: the Edessa flood of 201

Kind: story · Census id: none of its own; told within `syriac-edessa-nisibis` · Date gathered: 2026-12-07

## Sources held

| Id | Work and author | Written where, when, and how long after | Whose: own, friend, outsider, opponent, later writer | File |
|---|---|---|---|---|
| S1 | The archive record of the flood and of King Abgar's orders, signed by the scribes of Edessa, Mar Yahab bar Shemesh and Qayoma bar Magartat, and lodged in the city's archive by its keepers Bar Din and Bulid. It survives only inside the Chronicle of Edessa (S2), which copied it whole. Held in two printed versions of the Syriac: Cowper's English (made from Assemani's Syriac, 1719, in Assemani's reordering) and Guidi's Latin (1903, in the order of the one manuscript, Vatican Syriac 163) | Edessa. By its own closing lines, written down by the city's scribes at the time of the flood, in or after November of year 513 (about 201); it names the five years of tax relief, so in its present form it may have been closed later, but it does not say when (R16) | own: the royal scribes and archive keepers of Edessa, writing for the king, of their own city's disaster | `chronicle-of-edessa_cowper.txt` lines 53-59; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` lines 604-690 |
| S2 | The Chronicle of Edessa (its title in the manuscript: "a history of events by way of compendium"), anonymous; its compiler's own short entries around the record | Edessa. Its last entries reach year 850 (about 539) and the Persian raid that followed; so written about 540 or a little after, some 340 years after the flood | later writer: an Edessene Christian chronicler working from the city's archive; he sets the flood first in his book and counts it as the first of four floods | `chronicle-of-edessa_cowper.txt` lines 32-36, 41-67, 251-255; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` lines 604-712, 1378, 1451-1465 |
| S3 | Elias of Nisibis, Chronography, in Brooks's Latin; its entries on the kings of Edessa and of Rome, each drawn from a named older list | Nisibis, 1018/19; more than 800 years after | later writer: a Church of the East bishop, drawing on a "Series of the kings of Edessa" he names | `elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt` lines 4447-4473 |
| S4 | Jerome's Latin of Eusebius's Chronicle, one entry citing Julius Africanus on an Abgar of Edessa | Written 380-381 in the Latin west, from Eusebius's Greek of the early 300s, citing Africanus of the early 200s | outsider: Greek and Latin chroniclers outside Edessa | `jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` lines 43602-43603 |

## Not held

- The Syriac original of the Chronicle of Edessa in readable form. Assemani's Bibliotheca Orientalis I (1719, `assemani_bibliotheca-orientalis-tomus1-de-scriptoribus-syris-orthodoxis-lat_1719.txt`, from line 81800) prints the Syriac, but its OCR is unreadable garbage; the file is held only for Assemani's loose Latin paraphrase and notes. Guidi's Syriac text volume (Chronica minora I, textus) and Hallier's edition (1892, Syriac with German) are not in the Library. So every quote here is rendered from the printed English and checked against Guidi's Latin, never from the Syriac.
- The Chronicle of Zuqnin (the chronicle once given to Dionysius of Tel-Mahre), which by Assemani's note (Assemani line 81900 area, and Cowper's note 8 at `chronicle-of-edessa_cowper.txt` line 272) dates this same flood to the year of Abraham 2232, about 216. Not in the Library; known here only through a modern note, so it gives no row.
- Agapius of Mabbug and the Chronicle of 1234: not in the Library. Michael the Syrian (held, tome 1) was searched under Severus's reign and does not tell the flood.

## The sweep

What was searched: the Library's map for `syriac-edessa-nisibis` (58 works in 29 files) was read through by work, note and locus. Of these only two files bear on the happening: the Chronicle of Edessa in Cowper's English (`chronicle-of-edessa_cowper.txt`, opened whole, 402 lines) and in Guidi's Latin (`chronica-minora-pars-prior-versio-lat_guidi1903.txt`, opened at the Chronicon Edessenum, file lines 542-1470). The founding documents (Doctrine of Addai, Abgar documents, Acts of Thaddaeus, Acts of Thomas), the martyr acts, Aphrahat, Ephrem, the Odes, Tatian, Philo, Josephus, Palladius, Egeria, the Synodicon and the rest were checked by grep for the river's names, the year 513, "flood" and "inundat-" in each file, and none tells this flood. Barhebraeus vol. 3 (on the map) has the Daisan only in its index.

Names searched across the whole Library (`cic/texts/`): Daisan, Daysan, Daiṣan, Daïsan, Daifan (long-s OCR), Scirtus, Skirtos, Σκιρτ-, Yahab, Magartat, Bar Shemesh, "513" beside Edessa, and flood words in Latin, French and English beside Edessa. About 40 files name the river; each passage was opened. Those that tell a flood of Edessa tell the later floods, not this one: Procopius, Buildings II.7 (`procopius_buildings_stewart1888.txt` 1719-1736), Zachariah Rhetor (`zachariah-rhetor_chronicle_hamiltonbrooks1899.txt` 10083-10087), Malalas, Theophanes, Procopius's Secret History, and Elias of Nisibis under year 836 (`elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt` 5315-5317): all the flood of 525. Matthew of Edessa's editor (Dulaurier, a modern note) lists Edessa's floods without this one. Barhebraeus, Ecclesiastical Chronicle I (`barhebraeus_chronicon-ecclesiasticum-vol1-lat_abbeloos-lamy1872.txt` 4221-4237), tells that Bardaisan was named from the Daisan and that the apostle Addai walled off a torrent on the city's west side: a thirteenth-century tradition about the river, not about this flood; set aside. Assemani's Latin (above) was read beside Guidi: it is a free paraphrase of the same record, set aside for Guidi's close Latin and Cowper's English.

`python cic/engine/shelf_leads.py syriac-edessa-nisibis` was run (after building the Library index). Its name forms are the tradition's own (Ephrem, Tatian, Bar Hebraeus, Aphrahat, the entry names): 307 off-shelf files, none bearing on a flood; the top fifteen were opened at their passages and none tells it. A second run with the happening's own forms (`--form` Daisan, Daysan, Daiṣan, Scirtus, Skirtos, Magartat, Bar Shemesh, Bar Šemeš, the tradition forms excluded) gave 24 files, each opened at its passages: only Assemani (the same record, set aside above) holds; the rest are the river's name, Bardaisan's name, or the flood of 525.

Files opened in all: about 45. Used: Cowper and Guidi (S1, S2), Elias (S3, for the kings' reigns), Jerome (S4, for an outsider's word on Abgar). Main source set aside: Assemani, as a paraphrase of what Guidi gives closely. Census and map gave leads only.

Two held sources the map lacks for this subject: Elias of Nisibis (S3) and Jerome's Chronicle (S4).

### Shelf rows to add

| Census id | File | Work and author | Locus | Role | What the passage shows | voice_of, where `cic/corpus-map/README.md` calls for it |
|---|---|---|---|---|---|---|
| syriac-edessa-nisibis | `elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt` | Elias of Nisibis, Chronography (Brooks's Latin) | entries from the "Series regum Edessae", file lines 3979-4502 | context | the reigns of the kings of Edessa by the Seleucid year, among them "Abgar filius Ma'nu" from year 489 | none |
| syriac-edessa-nisibis | `jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` | Jerome, Latin of Eusebius's Chronicle | file lines 43602-43603 | context | Africanus, by Jerome, calls an Abgar of Edessa "uir sanctus", a holy man | none |

## Rows

| Row | The source's own lines, word for word | Rendering, where the lines are not modern English | The place and time it speaks of | Source id, file and lines | Confidence (Documented, Widely Accepted, Dominant Modern Reconstruction, Contested, Inferential-Thin) | Theme | Home | Told elsewhere on the tree |
|---|---|---|---|---|---|---|---|---|
| R1 | `chronicle-of-edessa_cowper.txt` "In the year 513, in the reign of Severus, and in the reign of Abgar the king, son of Maano the king, in the month Tishrin the latter (i. e., November)"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "Anno 513, imperante Severo, sub Abgaro rege filio regis Ma'nu" | In the year 513, when Severus was emperor and Abgar son of King Ma'nu was king, in the month of Second Tishrin, that is November. | Edessa, November of year 513 (about 201) | S1, Cowper 53-53; Guidi 607-608 | Documented | Date and rulers | this story | syriac-edessa-nisibis |
| R2 | `chronicle-of-edessa_cowper.txt` "the fountain of water which proceeds from the great palace of Abgar the great king increased, and it prevailed, and it went up according to its former manner, and overflowed and ran out on all sides, so that the courts and the porches and the royal houses began to be filled with water"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "fons ex magno (maiori) palatio" … "iuxta morem" | The spring that flows from the great palace of Abgar the great king rose. It rose as it had done before, overflowed and ran out on every side, until the courtyards, the colonnades and the royal buildings began to fill with water. | Edessa, the royal palace by the spring, November 201 | S1, Cowper 53-53; Guidi 608-611 | Documented | The waters | this story | |
| R3 | `chronicle-of-edessa_cowper.txt` "And when our lord Abgar the king saw it, he went up to the level ground on the hill above his palace, where dwell and reside those who do the work for the government"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "Abgar rex in locum montis tutum" … "ubi sedem et domicilium ha" | When our lord King Abgar saw it, he went up to the level ground on the hill above his palace, where the king's workmen lived. | Edessa, the hill above the palace | S1, Cowper 53-53; Guidi 613-617 | Documented | The waters | this story | |
| R4 | `chronicle-of-edessa_cowper.txt` "And while the wise men considered what to do to the waters which had so greatly increased, it happened that there was a great and violent rain in the night, and the Daisan (river) came, neither in its day, nor in its month"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "noctu imber magnus ac vehemens. Quare tum flumen Daysan, die et" … "mense non suo" | While the skilled men were working out what to do about the rising water, a great and violent rain fell in the night. The river Daisan came down, out of its day and out of its month. | Edessa, the night of the flood | S1, Cowper 53-53; Guidi 617-620 | Documented | The waters | this story | |
| R5 | `chronicle-of-edessa_cowper.txt` "And strange waters came; and they encountered the cataracts (? flood gates) which were fastened with great pieces of iron" … "the waters rose like a great sea beyond the walls of the city. And the waters began to come down from the apertures of the wall into the city"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "factum est velut mare latum extra urbis moenia" | Water from outside came down and met the floodgates, which were sheathed in heavy iron and braced with iron bars. It could not get through them, so it rose outside the city walls like a great sea, and began to spill into the city through the openings in the wall. | Edessa, the river's entry in the city wall | S1, Cowper 53-53; Guidi 620-626 | Documented | The waters | this story | |
| R6 | `chronicle-of-edessa_cowper.txt` "And Abgar the king stood on the great tower which was called that of the Persians, and saw the water by the light of torches, and he commanded, and they took away the gates and the eight cataracts (? flood-gates) of the western wall of the city where the river flowed out"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "in magna turri quae Persarum vocatur" | King Abgar stood on the great tower called the Tower of the Persians and watched the water by torchlight. He gave the order, and they lifted the gates and the eight floodgates in the western wall, where the river flowed out. | Edessa, the Tower of the Persians and the western wall | S1, Cowper 53-53; Guidi 626-630 | Documented | The waters | this story | |
| R7 | `chronicle-of-edessa_cowper.txt` "But that very hour the waters broke down the western wall of the city, and entered the city, and overthrew the great and beautiful palace of our lord the king, and they carried away everything that was found before them, the desirable and beautiful edifices of the city, whatever"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "omnia quae prope flumen sita erant ad meridiem et septentrionem" | In that same hour the water broke down the western wall and poured into the city. It threw down the great and beautiful palace of our lord the king, and swept away everything in its path: the fine buildings of the city, all that stood near the river to the south and the north. | Edessa, the city along the river | S1, Cowper 53-53; Guidi 630-635 | Documented | The losses | this story | |
| R8 | `chronicle-of-edessa_cowper.txt` "And they destroyed the temple of the church of the Christians."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "aedis sacrae Christianorum irruperunt" | And the waters wrecked the hall of the Christians' church. (The Syriac is not held. Cowper has "the temple of the church"; Guidi's Latin has the waters "burst into the temple of the sacred house of the Christians", and Guidi glosses "temple" as the part of the church where the people stood. Both say a building of the Christians was struck; neither says more of it.) | Edessa, November 201 | S1, Cowper 53-53; Guidi 635-636 | Documented | The Christians' church | this story | syriac-edessa-nisibis |
| R9 | `chronicle-of-edessa_cowper.txt` "And there were killed by that occurrence more than two thousand men, upon many of whom as they slept in the night the waters came suddenly, and they were drowned, and the city was filled with the sound of lamentation."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "hominum perierunt, quorum multos noctu dormientes aquae" … "urbs autem gemitibus et lamen" | More than two thousand people died. The water came suddenly on many of them as they slept in the night, and they drowned. The city was filled with the sound of mourning. (Guidi's scan reads the figure as "9000"; Cowper and Assemani both give two thousand, so the scan's digit is taken as an OCR fault.) | Edessa, the night of the flood | S1, Cowper 53-53; Guidi 636-639 | Documented | The losses | this story | |
| R10 | `chronicle-of-edessa_cowper.txt` "And when Abgar the king saw this destruction which had befallen, he commanded that all the craftsmen of the city should remove their cottages (or huts) from near the river, and that no man should build near the river any cottage."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "iussit omnes urbis artifices longe a flumine tabernas habere" | When King Abgar saw the ruin, he ordered all the city's craftsmen to move their workshops away from the river, and forbade anyone to build a workshop near it. | Edessa, after the flood | S1, Cowper 55-55; Guidi 639-641 | Documented | The king's orders | this story | |
| R11 | `chronicle-of-edessa_cowper.txt` "And by the wisdom of measurers and men of skill the cottages were placed so that the breadth of the river might be increased, and they added to its former measure. For if the waters were many and strong, the width of the river was too small to receive the water of twenty-five brooks with what they gathered from all sides."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "torrentium qui ex omni" | On the advice of surveyors and skilled men the workshops were set back so the river could be made wider than before. The river was too narrow to carry the water of twenty-five streams that gathered into it from every side when the water was high and strong. | Edessa, the river's course through the city | S1, Cowper 55-55; Guidi 641-647 | Documented | The king's orders | this story | |
| R12 | `chronicle-of-edessa_cowper.txt` "And Abgar the king commanded that all who lived in the porch, and were occupied over against the river, from Tishrin the former to Nisan (October to April), should not lodge in their cottages, except the islanders (Gazireans) who kept the city, five of whom should lodge on the wall above the place where the waters entered the city all the time of winter"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "Quicunque autem strepitum audiverit et rei neglegens non exiverit" … "clamans «ecce aquae», neglegenliae poena ab eo exigebatur, quod" … "regis iussum sprevisset" | King Abgar ordered that the craftsmen of the colonnade facing the river should not sleep in their workshops from October to April. Five of the guards who kept the city were to sleep on the wall above the river's entry all winter. Anyone who heard the sound of water coming in at night and did not go out crying "The waters!" was punished for scorning the king's order. | Edessa, each winter from then on | S1, Cowper 55-55; Guidi 647-676 | Contested | The king's orders | this story | |
| R13 | `chronicle-of-edessa_cowper.txt` "And this commandment was decreed from this time wherein it was so to the end of the world."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "in perpetuum valere debebat" | This order was made from that time on, to stand for ever. | Edessa, from 201 on | S1, Cowper 55-55; Guidi 676-677 | Documented | The king's orders | this story | |
| R14 | `chronicle-of-edessa_cowper.txt` "Our lord Abgar the king commanded, and there was built for him a building for his royal house----a winter house at Tabara ----and there he dwelt all the time of winter; and in summer he came down to the new palace which was built for him at the fountain head. And his nobles also built for themselves buildings to live in, in the neighbourhood in which the king was"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "in foro supe" … "riori quod vocatur B[eth] Sahraye" | Our lord King Abgar had a winter house built for himself at Tabara, and lived there all winter. In summer he came down to the new palace built for him at the head of the spring. His nobles built houses near where the king lived, in the upper market called Beth Sahraye. | Edessa, after the flood | S1, Cowper 57-57; Guidi 677-683 | Documented | Relief and rebuilding | this story | |
| R15 | `chronicle-of-edessa_cowper.txt` "And in order to restore the welfare of the former city, Abgar the king commanded, and the tributes due from those within, and from those who dwelt in towns, and in hamlets, were remitted: and tribute was not demanded from them for five years, until the city was enriched with men, and was crowned with buildings."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "tributorum immunes fuerunt per quinque annos" | To bring back the city's former well-being, King Abgar cancelled the taxes owed by those inside the walls and by those in the towns and villages. No tax was asked of them for five years, until the city was full of people again and crowned with buildings. | Edessa and its countryside, the five years after the flood | S1, Cowper 57-57; Guidi 683-687 | Documented | Relief and rebuilding | this story | |
| R16 | `chronicle-of-edessa_cowper.txt` "Now Mar Yahab Bar Shemesh, and Kajuma Bar Magartat, the scribes of Edessa, recorded this event, and the command of Abgar the king: and Bar Din and Bulid, who are prefects over the archives of Edessa, received and deposited it within them"; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "edictum conscripsere Maryabh Bar Sémes et Qayoma Bar Magartat" | Mar Yahab bar Shemesh and Qayoma bar Magartat, the scribes of Edessa, wrote down this event and King Abgar's order. Bar Din and Bulid, keepers of the archive of Edessa, received it and lodged it there as officers trusted by the city. | Edessa, the city archive, at the time | S1, Cowper 59-59; Guidi 687-690 | Documented | The record | this story | |
| R17 | `chronicle-of-edessa_cowper.txt` "As we learn from the former histories, behold the waters have four times broken down the walls of the blessed [city] and overthrown its towers, and choked its children, since Messiah ascended to his glorious Father. The first time its walls were broken down was in the days of Severus the king of the Romans, which was An. 513, by the reckoning of the Ionians (Greeks), in the month Tishrin the latter."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "Prima vice sub Severo imperatore Romanorum" | As we learn from the earlier histories, the waters have broken down the walls of the blessed city four times since the Messiah went up to his glorious Father, throwing down its towers and drowning its children. The first time was under Severus, emperor of the Romans, in the year 513 by the Greek reckoning, in November. (The others: year 614 under Diocletian, year 724 under Honorius and Theodosius when Rabbula was bishop, year 836 under Justin.) | Edessa, looking back from about 540 | S2, Cowper 255-255; Guidi 1451-1465 | Documented | Later memory | this story | |
| R18 | `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "NARRATIONES FACTORUM IN BREVITATEM COACTAE" … "Anno 513, imperante Severo" … "coeperunt Reges regnare Edessae"; `chronicle-of-edessa_cowper.txt` "In the year 180 kings began to rule in Edessa." | In the manuscript the chronicle, "Accounts of events in brief", opens with the flood record, and only after it begins its year-list: "In the year 180 kings began to rule in Edessa." (Assemani and so Cowper moved the flood into year order; Guidi keeps the manuscript's order.) | the Chronicle of Edessa, about 540 | S2, Guidi 604-692; Cowper 36-41 | Documented | Later memory | card | |
| R19 | `chronicle-of-edessa_cowper.txt` "The year 465, in the month Tammuz, on the eleventh day (i.e., July 11th, 154 A.D.), Bardesanes was born."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "die undecima mensis tamm uz (iulii), natus est Bar" | In the year 465, on the eleventh of Tammuz (July), Bardaisan was born. | Edessa, year 465 (about 154) | S2, Cowper 49-49; Guidi 709-710 | Documented | Context | bardaisan-of-edessa | bardaisan-of-edessa |
| R20 | `chronicle-of-edessa_cowper.txt` "And in the year 517, Abgar built a palace in his own citadel (? town)."; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` "Anno 517, Abgarus palatia in oppido suo aedificavit." | In the year 517 Abgar built palaces in his own town. | Edessa, year 517 (about 205) | S2, Cowper 61-61; Guidi 712-712 | Documented | Relief and rebuilding | card | |
| R21 | `chronicle-of-edessa_cowper.txt` "In the year 624, Conon the bishop laid the foundations of the Church of Edessa; and Sha'ad, the bishop who came after him, built and finished the structure." | In the year 624 Bishop Qona laid the foundations of the church of Edessa, and Sha'ad, the bishop after him, built and finished it. | Edessa, year 624 (about 313) | S2, Cowper 67-67 | Documented | Context | syriac-edessa-nisibis | syriac-edessa-nisibis |
| R22 | `elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt` "Eo regnavit Abgar filius Ma'nu rex Edessae." … "Eo regnavit Severus rex [Romanorum]." | In that year (489) Abgar son of Ma'nu began to reign as king of Edessa. … In that year (504) Severus began to reign as emperor of the Romans. | Edessa and Rome, years 489 and 504 (about 177 and about 193) | S3, Elias 4447-4473 | Documented | Date and rulers | card | |
| R23 | `jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` "Abgarus uir sanctus regnauit Edes" … "sae ut uult Africanus." | Abgar, a holy man, reigned at Edessa, as Africanus has it. (Set in the Chronicle beside the reign of Macrinus, about 218. Which Abgar is meant, and what "holy" meant to Africanus, the entry does not say.) | Edessa, an Abgar of the early 200s, seen from outside | S4, Jerome 43602-43603 | Inferential-Thin | Context | card | |

## Core of their own sources

Each of their own sources, whole (`Focus.md`, Their own weight).

| Source id | What it is chiefly about, in a line | Its parts, with lines: what each is about, and its rows, or why it does not bear on the subject | Core rows: those that carry what it is chiefly about |
|---|---|---|---|
| S1 | The night the spring and the Daisan broke into Edessa, what it destroyed, and what King Abgar ordered so it would not happen again | Date and rulers (Cowper 53; Guidi 607-608): R1. The rising of the spring and the king's move to the hill (Cowper 53; Guidi 608-617): R2, R3. The night rain, the river, the floodgates, the king on the tower, the wall's fall (Cowper 53; Guidi 617-631): R4, R5, R6. What was lost: palace, buildings, the Christians' church, more than two thousand dead, mourning (Cowper 53; Guidi 631-639): R7, R8, R9. The king's orders: workshops moved, river widened, winter rule and night watch, for ever (Cowper 55; Guidi 639-677): R10, R11, R12, R13. Relief and rebuilding: winter house, new palace, nobles' houses, five years without tax (Cowper 57; Guidi 677-687): R14, R15. The record's signature and lodging (Cowper 59; Guidi 687-690): R16 | R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R15 |
| S2 | Edessa's kings, bishops, buildings and disasters, year by year to about 540 | The flood record set first (S1, above). The year-list from year 180 (Cowper 41-67, Guidi 692-712): R18, R19, R20, R21. Entries from the fourth to the sixth century on bishops, councils, wars, famines and the later floods (Cowper 69-253): they bear on the flood only where they count it again, R17 (Cowper 255; Guidi 1451-1465) | R17, R18 |

## Their own weight

| Theme | Rows from their own sources | Rows from others |
|---|---|---|
| Date and rulers | 1 (R1) | 1 (R22) |
| The waters | 5 (R2, R3, R4, R5, R6) | 0 |
| The losses | 2 (R7, R9) | 0 |
| The Christians' church | 1 (R8) | 0 |
| The king's orders | 4 (R10, R11, R12, R13) | 0 |
| Relief and rebuilding | 2 (R14, R15) | 1 (R20) |
| The record | 1 (R16) | 0 |
| Later memory | 0 | 2 (R17, R18) |
| Context | 0 | 3 (R19, R21, R23) |

Where the surviving record is lopsided, and why: there is one account, and it is the king's. It was written by the royal scribes and lodged in the city archive, so it follows Abgar: what he saw, where he stood, what he ordered. Of its 16 rows, 11 are the water and the king's response. The people appear as craftsmen to be moved, guards to keep watch, taxpayers to be relieved, and more than two thousand dead without names. The Christians get one sentence: their church building was struck. No Christian voice tells the flood, nothing says how they met it or what they did after, and no source of theirs from the time survives. The only Christian hand is the chronicler of about 540, who copied the record whole and set it at the head of his book.

## What came of them

What later witnesses carried on and used, heaviest first: the thing the most witnesses show comes first (`Focus.md`, Their own weight).

| What was carried on or used | Each later witness who shows it, and when | Rows |
|---|---|---|
| The archive record itself, copied whole and placed first in the city's chronicle, ahead of its year-list | The Chronicle of Edessa's compiler, about 540 | R18, R16 |
| The flood remembered as the first of four times the waters broke Edessa's walls "since Messiah ascended" | The Chronicle of Edessa's compiler, about 540 | R17 |

## Dates, worded for the brief

| Event | Wording the brief may use | Fixed, worked out, or rough | Their own reckoning, for the notes page | Rows |
|---|---|---|---|---|
| The flood | one November night, about the year 201 | worked out (Seleucid year 513 by the autumn-new-year reckoning Edessa used; the month is fixed by the source) | year 513 of the Greeks, month of Second Tishrin; in the reign of Severus and of Abgar son of Ma'nu | R1, R17 |
| The night watch and winter rule | every winter, from October to April | fixed | from First Tishrin to Nisan | R12 |
| The tax relief | for five years | fixed | five years | R15 |
| Abgar son of Ma'nu begins to reign | about 177 | worked out | year 489 (Elias) | R22 |
| Severus begins to reign | Widely Accepted: 193 (told plainly as "the emperor Severus") | fixed by the wider record | year 504 (Elias) | R22 |
| Abgar builds palaces in his town | about 205 | worked out | year 517 | R20 |
| The later floods counted with it | about 303, about 413, about 525 | worked out | years 614 (Iyar), 724 (18 Adar, a Tuesday), 836 | R17 |
| Bardaisan born | about 154 | worked out | 11 Tammuz, year 465 | R19 |
| The church of Edessa founded by Qona | about 313 | worked out | year 624 | R21 |
| The chronicle written | about 340 years later | rough | its last entries are in year 850, the 13th year of Justinian | R17, R18 |

## Quotes offered

| Quote, as printed | File and lines | The original, with its file and lines, or "not held" once the Library is searched | Rendering in today's English, made from the original where held | Home |
|---|---|---|---|---|
| "and the Daisan (river) came, neither in its day, nor in its month." | `chronicle-of-edessa_cowper.txt` 53 | not held: the Syriac is not in the Library in readable form (Assemani's print is unreadable OCR; Guidi's Syriac volume and Hallier are not held). Guidi's Latin, `chronica-minora-pars-prior-versio-lat_guidi1903.txt` 619-620, was used as a check | "The river Daisan came down, out of its day and out of its month." (from the printed English, checked against Guidi's Latin) | this story |
| "the waters rose like a great sea beyond the walls of the city." | `chronicle-of-edessa_cowper.txt` 53 | not held (as above); Guidi's Latin, 623-625, checked | "The water rose outside the city walls like a great sea." (from the printed English) | this story |
| "And they destroyed the temple of the church of the Christians." | `chronicle-of-edessa_cowper.txt` 53 | not held (as above); Guidi's Latin, 635-636, checked: it has the water "burst into" the building | "And the waters wrecked the hall of the Christians' church." (from the printed English, checked against Guidi's Latin) | this story |
| "upon many of whom as they slept in the night the waters came suddenly, and they were drowned, and the city was filled with the sound of lamentation." | `chronicle-of-edessa_cowper.txt` 53 | not held (as above); Guidi's Latin, 637-639, checked | "The water came suddenly on many of them as they slept in the night, and they drowned. The city was filled with the sound of mourning." (from the printed English) | this story |
| "and tribute was not demanded from them for five years, until the city was enriched with men, and was crowned with buildings." | `chronicle-of-edessa_cowper.txt` 57 | not held (as above); Guidi's Latin, 686-687, checked | "No tax was asked of them for five years, until the city was full of people again and crowned with buildings." (from the printed English) | this story |
| "Now Mar Yahab Bar Shemesh, and Kajuma Bar Magartat, the scribes of Edessa, recorded this event, and the command of Abgar the king" | `chronicle-of-edessa_cowper.txt` 59 | not held (as above); Guidi's Latin, 687-689, checked | "Mar Yahab bar Shemesh and Qayoma bar Magartat, the scribes of Edessa, wrote down this event and King Abgar's order." (from the printed English) | this story |

## Connections

| What passed to or from another entry on the tree | The other entry | Kind of tie (met, taught, wrote to, received from) | Rows |
|---|---|---|---|
| The record shows a building of the Christians standing in Edessa in November 201 and struck by the flood; the story is told within this tradition, and its chronicler of about 540 was one of its heirs | syriac-edessa-nisibis | told within; its later chronicler kept the record | R8, R17, R18, R21 |
| The same chronicle sets Bardaisan's birth at Edessa about 154, so he was a grown man in Abgar's Edessa in 201. The record does not name him or say where he was | bardaisan-of-edessa | same city and same chronicle; no tie in the record | R19 |

## Words to explain

| Word | The plain word to say first |
|---|---|
| Second Tishrin (Tishrin the latter) | November |
| the Daisan | the river that runs through Edessa |
| cataracts | floodgates in the city wall |
| the temple of the church of the Christians | the hall of the Christians' church |
| scribes (notaries) of Edessa | the city's official writers |
| archives, prefects over the archives | the city's record office, and its keepers |
| tribute | taxes |
| the porch | the colonnade where craftsmen worked |
| islanders (Gazireans), praetorians | the guards who kept the city |
| Beth Sahraye | the upper market quarter |
| the reckoning of the Greeks, year 513 | the calendar Edessa used |

## Do not say

| A wording a writer could get wrong | The right wording | Rows |
|---|---|---|
| "the first (or oldest) church building in the world" | the record shows a Christians' church building at Edessa in 201; it makes no claim about firsts | R8 |
| "2,000 Christians died" or "the Christians were drowned" | more than two thousand people of the city died; the record does not say who they were | R9 |
| "God sent the flood", "a judgment on the city" | the record gives no cause but the spring, a great night rain and the river coming "out of its day and out of its month" | R2, R4 |
| "the king fled" | he went up to the hill above his palace, and later stood on the Tower of the Persians and gave orders | R3, R6 |
| "the waters drowned anyone who ignored the king's command" | anyone who heard the water and did not raise the alarm was punished for scorning the king's order. Cowper's "the waters should drown the contempt" is not borne out by Guidi's Latin; the two printed versions differ here and the Syriac is not held | R12 |
| "King Abgar, a Christian, ..." or "Abgar helped rebuild the church" | the record calls him "our lord Abgar the king" and says nothing of his faith or of the church's rebuilding | R8, R14, R15, R23 |
| "the Christians rebuilt their church after the flood" | the record says nothing of a rebuilding; Qona's church of about 313 is a separate entry a century later, and the chronicle does not link the two | R8, R21 |
| "the city's pagan scribes" | the scribes are named, not described; the record does not give their faith | R16 |
| "Bardaisan saw the flood" | the chronicle gives his birth year only; nothing places him at the flood | R19 |
| "two thousand dead" (dropping the qualifier) | "more than two thousand" | R9 |
| "in 202" or "in 216" | about 201 | R1, R17 |
| "the flood swept the church away" | the waters struck or wrecked it; the record does not say it was swept away whole | R8 |

## Not for the brief

- Assemani's and Cowper's conversion of year 513 to AD 202 (Cowper note 106 at `chronicle-of-edessa_cowper.txt` 368; Assemani's note at 81900 area), from Assemani's view that the chronicle counts the birth of Christ at year 311: a modern reckoning; the brief says about 201.
- Assemani's judgment (repeated by Cowper, line 368) that the archive keepers were pagans though the king was a Christian, and Cowper's inference that the Christians "had a house of worship then" called a temple and that they "monopolize the word Church": modern opinion.
- The map's note that the record names "the earliest dated church building on record": a modern judgment; it stays out.
- Cowper's note 9 (line 274) that the palace stood where the citadel of Urfa stands: modern.
- The dating of this flood to about 216 in the Chronicle of Zuqnin, known only through Assemani's note: not held.
- Guidi's gloss of "templum" as the part of the church where the people stood (line 635): a modern editor's reading of a word; used only to guide the plain word "hall", not told as fact.
- R23, rated Inferential-Thin: that Africanus's "holy" Abgar is the Abgar of the flood, or that he was a Christian.

## Census leads the sources do not hold

- The census dates `syriac-edessa-nisibis` from "c. 201". The sources hold that a Christians' church building stood at Edessa in November 201; they do not say when the community began.

## Waiting list

| A piece with no home yet | Rows | The home it needs |
|---|---|---|
| The later floods of Edessa (about 303, about 413, about 525), the last told at length by Procopius, Zachariah Rhetor, Malalas and the chronicle itself | R17 | a story on an existing entry's card, or the era |
