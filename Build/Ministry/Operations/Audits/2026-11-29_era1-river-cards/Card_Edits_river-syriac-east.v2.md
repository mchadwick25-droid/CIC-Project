# Card edits: river Syriac East, whole-river card (lane 1), version 2

Writer: river card writer, lane 1, 2026-11-29. Spec: `River_Card_Spec_v2.md`. File: `river-syriac-east.v2.layout.json`. It replaces the era-bound draft `river-syriac-east.layout.json` and its edits file, which stay as they were. Keys exactly as the spec: id, lane, title, dates, datesNote, shortDescription, timeline, influential, legacy, uncertain, briefSources, modernWorks. No census file, page or other live file was edited, and nothing was committed.

Method. Every dated line rests on an old source opened at its lines in `cic/texts/`; every quote in the Quote column below was machine-checked to occur in the cited lines (whitespace, line-end hyphens and XML tags ignored). Lines that say "<historian>, in <work>, summarizes" are the sweep: each carries `confidence` "Dominant Modern Reconstruction" and was read at its lines. Line numbers are the file's own. Where the file is XML the lines hold markup, which the quote leaves out. A line whose Work column starts "The tree's entry" rests on the census entry, and no source was opened for it.

## Historians used, and what could not be opened

| Historian | Held in `cic/texts/` | Used |
|---|---|---|
| Wigram, Introduction to the History of the Assyrian Church (1910) | wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt | Yes: the church to 640, sweep lines |
| Wigram, The Assyrians and their Neighbours (1929) | wigram_assyrians-and-their-neighbours_1929.txt | Yes: Timur to 1915, sweep lines |
| Labourt, Le christianisme dans l'empire perse (1904) | labourt_le-christianisme-dans-l-empire-perse-sassanide-fra_1904.txt | Yes: one sweep line, where he and Wigram differ |
| Mingana, Early Spread of Christianity in India (1926) | mingana_early-spread-of-christianity-in-india_mingana1926.txt | Yes, for the documents he prints (the colophon of 1301, the bishops of 1490 and 1504, Timothy's letter), not for his argument |
| Badger, The Nestorians and their Rituals (1852) | badger_nestorians-and-their-rituals-v1_1852.txt | Yes, as a witness of 1852 and for the autobiography he prints; labelled an Anglican who disliked Rome's work |
| Saeki, The Nestorian Monument in China (1916) | not found: `ls cic/texts \| grep -i saeki` returns nothing; the corpus map has no entry | No. Modern works only. Legge 1888 (held) is used for the stele. |
| Wright, A Short History of Syriac Literature (1894) | not found: the only held Wright files are `wright_political-poems-and-songs-v2_1861.txt`, `wright_centennial-encyclopaedia-of-the-african-methodist-episcopal-church_1916.txt` and Wright's Joshua the Stylite and Julian volumes | No. Modern works only. |
| Rae, The Syrian Church in India (1892) | not found | No. Modern works only. |
| Burkitt, Early Eastern Christianity (1904) | not found (the held Burkitt file is the Tyconius edition, not this book) | No. Modern works only. |
| Atiya; Baum and Winkler; Wilmshurst; Moffett; Barsoum; Mar Aprem; Mundadan; Joseph | in copyright, not held | No. Listed in `modernWorks` with a one-line note on what each covers; never quoted. |

Not on the approved list but used as old witnesses: Legge's English of the stele of 781 (Legge's own lecture is quoted only for the year 845 and Wu Tsung's edict, never for his judgment); Maclean and Browne (1892), members of the Archbishop of Canterbury's mission, for what the mission said of itself and for the patriarch at Qudshanis; Naayem (1921) as an eyewitness. None of these is a sweep line.

## What the census holds on this lane

Census `movements` with `laneOrder` 1, all eras: 48 entries (`laneLabel` "Syriac East & Asia"), dates and `shortDescription`, `timeline`, `livingEvidence` and the 59 edges that touch them read. Only `syriac-edessa-nisibis` has a `timeline` (era 1, 9 periods in the census, 8 reused here from the earlier draft and its own lines). The 47 other entries have no card text; the periods after 410 therefore rest on the old sources opened here and on the historians, with the census entries and edges as the index. Two of the entries carry the lane to today: `the-sayfo-and-the-syriac-diaspora` (`livingEvidence` grade CR, newest dated item 2015, none verified) and `the-malankara-churches-orthodox-and-jacobite` (CD, 2017); the Maronite entry `maronite-church-1815-1906` carries a dated statement of April 2025.

## Fields

### title, dates, datesNote

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Title is the page's name for the lane | `FAM` list, `cft-website/index.html` | - | 150291 | `{k:1,  name:"Syriac East"` |
| First dated line: Tatian named a heretic in the twelfth year of Marcus Aurelius, about 172 | Eusebius, Chronicle, in Jerome's Latin | `jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` | 43059-43060, 42910-42912 | "XII Tatianus hereticus agnoscitur" |
| "To today": no end date; dated evidence to 2015, 2017, 2025 | census `livingEvidence` of the three entries | - | - | `"newest dated item 2015"`; `"newest dated item 2017"`; `"newest dated item 2025"` |

### shortDescription

| Claim | Work | Evidence |
|---|---|---|
| Syriac is the language of Edessa and of worship on the river | census `syriac-edessa-nisibis` `shortDescription` and `legacy` | "Syriac Christians" and "Syriac is still a language of worship in the Assyrian Church of the East, the Syriac Orthodox Church, and the Eastern Catholic churches" |
| East across Persia to India and China | census `the-church-of-the-east-under-persia`, `st-thomas-christians-of-india`, `the-church-of-the-east-on-the-silk-road` | `legacy`: "its missions reached Central Asia and China along the Silk Road"; "St Thomas Christians of Kerala" |
| West into the mountains of Lebanon | census `maronite-christianity` `why` | "cut straight into the cliffs of Mount Lebanon" |
| Living names: Assyrian Church of the East, Chaldean Catholic Church, Syriac Orthodox Church, Maronite Church, St Thomas Christians | census `legacy` fields of `church-of-the-east-chaldean-consolidation`, `syriac-orthodox-west-syriac-christianity`, `maronite-christianity`, `st-thomas-christians-of-india` | each name appears in the entry's own `legacy` or `livingEvidence` |

### timeline

Each row: the card line, then its work, file, lines and a verbatim quote. A historian line carries `confidence` "Dominant Modern Reconstruction". Periods run on the river's own turning points: the founding stories, Tatian, the flood, Aphrahat and the Persian persecution, Nisibis and Ephrem, 410 and 424, Edessa's school, Chalcedon, the Arab conquest, India and China, the caliph's centuries, the Mongols, Timur and the divided patriarchate, the Maronites and Rome, the Chaldean line, Malabar, the war.

#### Before the record is clear: What the founding stories say

Witness: Eusebius of Caesarea, Church History, and the Doctrine of Addai, a later work

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| date unknown | Eusebius writes that Abgar, who ruled the nations beyond the Euphrates, was ill with a disease no human skill could cure. Hearing of Jesus, he sent a message asking him to heal him. | Eusebius, Church History I.13.1-2 | `npnf201_eusebius-church-history-life-of-constantine.xml` | 9467-9472 | "being afflicted with a terrible disease which it was beyond the power of human skill to cure" |
| date unknown | Eusebius says Jesus answered with a letter. In it he said he would send one of his disciples to cure the king, and promised salvation to the king and all his house. | Eusebius, Church History I.13.3 | `npnf201_eusebius-church-history-life-of-constantine.xml` | 9474-9478 | "promised salvation to himself and all his house" |
| date unknown | Eusebius says that after Jesus rose and went up into heaven, Thomas, one of the twelve apostles, sent Thaddeus, one of the seventy disciples, to Edessa to preach. | Eusebius, Church History I.13.4 | `npnf201_eusebius-church-history-life-of-constantine.xml` | 9480-9496 | "under divine impulse sent Thaddeus" |
| date unknown | Eusebius says he took the letters from the archives of Edessa, where the registers hold the acts of Abgar, and translated them word for word from the Syriac. | Eusebius, Church History I.13.5 | `npnf201_eusebius-church-history-life-of-constantine.xml` | 9498-9500, 9519-9524 | "which we have taken from the archives and have literally translated from the Syriac language" |
| in the three hundred and fortieth year | In the account Eusebius copies, Thaddeus lodges with Tobias and heals Abgar by laying his hand on him. Abgar then orders the citizens to gather to hear Thaddeus preach. | Eusebius, Church History I.13.11-20 | `npnf201_eusebius-church-history-life-of-constantine.xml` | 9631, 9679-9681, 9767-9772 | "commanded the citizens to assemble early in the morning to hear the preaching of Thaddeus" |
| in the three hundred and forty-third year of the kingdom of the Greeks | The Doctrine of Addai tells the story at greater length. In the reign of Tiberius, it says, King Abgar, son of Ma'nu, sent a letter to Jesus at Jerusalem. After the ascension, Judas Thomas sent Addai, one of the seventy-two apostles, to Abgar. | Doctrine of Addai | `addai_doctrine-of-addai.txt` | 23, 25, 29 | "sent to Abgar, Addai the Apostle, who was one of the seventy-two Apostles" |
| date unknown | The Doctrine of Addai says Addai built a church in Edessa and churches in the villages around it, and appointed deacons and elders in them. Before he died, it says, he put Aggai in his place, made Palut an elder and Abshelama a deacon. | Doctrine of Addai | `addai_doctrine-of-addai.txt` | 75 | "he built churches, and completed and ornamented them, and appointed in them deacons and elders" |
| date unknown | The Doctrine says that years after Abgar's death one of his sons asked Aggai for gold headbands. Aggai refused, and the son had his legs broken as he sat expounding in the church. Aggai died before he could lay his hand on Palut. | Doctrine of Addai | `addai_doctrine-of-addai.txt` | 87-89 | "he sent, and broke his legs, as he was sitting in the church and expounding" |
| date unknown | The Doctrine says Palut went to Antioch, where its bishop, Serapion, gave him the hand of the priesthood, the laying on of hands that makes a priest. Serapion, it says, had received it from Zephyrinus, bishop of Rome. | Doctrine of Addai | `addai_doctrine-of-addai.txt` | 89 | "received the hand of the priesthood from Serapion, Bishop of Antioch" |

#### Date unknown to about 250: Historians differ on how early the church reached Persia

Witness: Wigram and Labourt, historians of the Church of the East; the old sources held here do not settle it

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that the gospel reached Mesopotamia, Adiabene and the later Persian Empire from teachers based at Edessa, a fit nursing mother, he says, for the churches of Persia and Armenia. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 1275-1292 | "nursing mother" |
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that a sixth-century history of the bishops of Adiabene acknowledges Adai as the apostle of Adiabene and Assyria, and says he ordained Pqida as its first bishop in 104. Wigram sees no reasonable ground for refusing Adai's historical character, though he thinks the history makes it almost impossible to identify him with the apostle Thaddeus. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 1370-1381, 1414-1423 | "absolutely" |
| date unknown | Labourt, in Le christianisme dans l'empire perse, summarizes his belief that the Persian empire held no organized Christian communities before the Sassanid dynasty. The church of the Roman Empire, he says, reached the Tigris only about 250. [DMR] | Labourt, Le christianisme dans l'empire perse sous la dynastie sassanide | `labourt_le-christianisme-dans-l-empire-perse-sassanide-fra_1904.txt` | 1687-1696 | "ne contenait pas de communautés chrétiennes organisées" |
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, agrees with much of the criticism of Labourt and Westphal, and summarizes that the bishop Papa, about 300, is a definite and important turning point in the church's history, though not its starting point. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 1348-1351 | "turning-point" |

#### About 154: Bardaisan is born, and later writes in Syriac

Witness: The Chronicle of Edessa, whose last entries fall under the emperor Justinian, for his birth; Eusebius of Caesarea, Church History, for his writings

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| in the year 465 of the Greeks, about 154 | Bardesanes is born. | Chronicle of Edessa 6 | `chronicle-of-edessa_cowper.txt` | 49 | "Bardesanes was born" |
| date unknown | Eusebius says Bardaisan, a most able man and a most skillful disputant in the Syriac tongue, wrote dialogues against the followers of Marcion and others, in his own language. His pupils, Eusebius says, translated them into Greek. | Eusebius, Church History IV.30.1 | `npnf201_eusebius-church-history-life-of-constantine.xml` | 26525-26527, 26633-26639 | "a most skillful disputant in the Syriac tongue" |

#### About 172: Tatian leaves the church and weaves the four Gospels into one

Witness: Tatian himself; Irenaeus, his opponent, writing not long after; Eusebius and Epiphanius, who wrote later

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| date unknown | Tatian says he was born in the land of the Assyrians. He was first taught in the doctrines of the Greeks, he says, and afterward in the faith he now proclaims. | Tatian, Address to the Greeks 42 | `anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` | 7457-7464 | "I was born in the land of the Assyrians" |
| after Justin's death | Irenaeus says that after Justin's death Tatian left the church and, puffed up by the thought of being a teacher, made up a teaching of his own. | Irenaeus, Against Heresies I.28.1 | `anf01_apostolic-fathers-justin-irenaeus.xml` | 33664-33668 | "he separated from the Church" |
| the twelfth year of Marcus Aurelius, about 172 | Eusebius's Chronicle names Tatian a heretic, one judged to have left the church's faith for a teaching of his own. | Eusebius, Chronicle, in Jerome's Latin | `jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` | 42910-42912, 43059-43060 | "XII Tatianus hereticus agnoscitur" |
| after Justin's death | Epiphanius says Tatian crossed from Rome to the East after Justin's death and set up his school first in Mesopotamia, the land between the rivers. | Epiphanius, Panarion 46.1 | `epiphanius_panarion-haer-34-64-gcs-bd2-grc_holl1922.txt` | 15997-16002 | "Μέσῃ τῶν ποταμῶν" |
| date unknown | Tatian puts together a combination and collection of the Gospels and names it the Diatessaron, Greek for through four. Eusebius, writing about 150 years later, says some still have it. | Eusebius, Church History IV.29.6 | `npnf201_eusebius-church-history-life-of-constantine.xml` | 26424-26433, 26479 | "which is still in the hands of some" |
| date unknown | The Doctrine of Addai, Edessa's founding story, pictures a great crowd gathering each day for prayer and for the reading of the Old and New Testament and of the Diatessaron. | Doctrine of Addai | `addai_doctrine-of-addai.txt` | 65, 219 | "to the reading of the Old and New Testament, of the Diatessaron" |

#### About 201: A flood at Edessa destroys the Christians' church

Witness: The Chronicle of Edessa, whose last entries fall under the emperor Justinian

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| November of the year 513 of the Greeks, in the reign of Severus, about 201 | After a great and violent rain in the night, the river breaks down Edessa's western wall. King Abgar watches the water by torchlight from a tower. The flood overthrows his palace, destroys the temple of the church of the Christians, and kills more than two thousand people, many of them asleep. | Chronicle of Edessa 8 | `chronicle-of-edessa_cowper.txt` | 53 | "they destroyed the temple of the church of the Christians" |
| at the time | The city's scribes record the flood and the king's command, and the keepers of the archives store the record. | Chronicle of Edessa 8 | `chronicle-of-edessa_cowper.txt` | 59 | "recorded this event" |

#### About 336 to 344: A teacher in Persia writes to those vowed to God, and the Persian king turns on the church

Witness: Aphrahat, in his own letters, and Sozomen, a Greek church historian of the next century

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| the six hundred and forty-eighth year of Alexander, about 336 or 337 | Aphrahat, a teacher in Persia, writes the first ten of his twenty-two discourses. | Aphrahat, Demonstration XXII.25 | `npnf213_gregory-great-ephraim-syrus-aphrahat.xml` | 28554-28561 | "The first ten I wrote in the six hundred and forty-eighth year" |
| date unknown | Aphrahat writes of the holy ones who have taken up virginity that they keep watch, sing psalms and pray, give their goods to the poor, and dwell apart from the daughters of Eve. | Aphrahat, Demonstration VI.1-2 | `npnf213_gregory-great-ephraim-syrus-aphrahat.xml` | 25779-25781, 25802-25808 | "they give them to the poor" |
| date unknown | Sozomen says that as the Christians grew in number, formed churches and appointed priests and deacons, the Magi, the priests who guarded the Persian religion, were deeply angered. | Sozomen, Church History II.9 | `npnf202_socrates-sozomen-ecclesiastical-histories.xml` | 28873-28877 | "the Magi, who as a priestly tribe had from the beginning in successive generations acted as the guardians of the Persian religion" |
| date unknown | Sozomen says Jewish people, also offended, brought charges to King Shapur against Symeon, bishop of the royal cities Seleucia and Ctesiphon: that he was a friend of the Roman emperor and told him Persian affairs. Shapur believed them, taxed the Christians heavily to make them give up their faith, then ordered their priests killed and their churches pulled down. | Sozomen, Church History II.9 | `npnf202_socrates-sozomen-ecclesiastical-histories.xml` | 28885-28899 | "Sapor believed these accusations" |
| the six hundred and fifty-fifth year of the Greeks, about 343 or 344 | Aphrahat writes his last twelve letters, in the thirty-fifth year of the Persian king. | Aphrahat, Demonstration XXII.25 | `npnf213_gregory-great-ephraim-syrus-aphrahat.xml` | 28554-28561 | "in the thirty-fifth year of the Persian King" |
| date unknown | In his own day, Aphrahat writes, many declare their faith and are killed. | Aphrahat, Demonstration XXI.23 | `npnf213_gregory-great-ephraim-syrus-aphrahat.xml` | 27988-27991 | "wherein many confess and are slain" |

#### About 337 to 373: Nisibis passes to Persia, and Ephrem moves to Edessa

Witness: The Chronicle of Edessa, and Socrates and Sozomen, Greek church historians of the next century

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| the year 649 of the Greeks, about 337 or 338 | Jacob, bishop of Nisibis, dies. | Chronicle of Edessa 17 | `chronicle-of-edessa_cowper.txt` | 77 | "died Mar Jacob, bishop of Nisibis" |
| 363 | The new Roman emperor, his army in danger of starving inside Persia, makes peace and gives up Nisibis. | Socrates, Church History III.22 | `npnf202_socrates-sozomen-ecclesiastical-histories.xml` | 11679-11697 | "giving up also Nisibis, a city of Mesopotamia" |
| date unknown | When Nisibis is handed to the Persians, Ephrem withdraws to Edessa, where he spends the rest of his life. | Barhadbeshabba, Cause of the Foundation of the Schools | `barhadbeshabba_cause-de-la-fondation-des-ecoles-po4-syr-fra_scher1908.txt` | 20435-20438 | "se retira à Édesse, où il passa le reste de sa vie" |
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that the college at Edessa owed its foundation to Ephrem and became the center of theological and Western culture for the Christians of the East. There were, as far as we know, no Christian schools in Persia, so one who wanted learning crossed the frontier. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 7315-7331 | "had become the centre of theological and Western culture to the Christians of the East" |
| date unknown | Sozomen says Bardaisan's son Harmonius put opinions of the Greek philosophers into songs. Ephrem, afraid the Syrians would take them up, wrote hymns to the same tunes by the church's teaching. From then on, Sozomen says, the Syrians sang Ephrem's hymns. | Sozomen, Church History III.16 | `npnf202_socrates-sozomen-ecclesiastical-histories.xml` | 32085-32103 | "From that period the Syrians sang the odes of Ephraim" |
| the ninth of June, the year 684 of the Greeks, about 373 | Ephrem dies. Palladius calls him the deacon of the church of Edessa. | Chronicle of Edessa 30 | `chronicle-of-edessa_cowper.txt` | 103 | "departed from the world Mar Ephraim" |

#### About 410 to 424: The Persian king frees the church, its bishops meet at the capital, and a later synod bars appeals to the West

Witness: The acts of the synods, in Chabot's French; Wigram for the sweep

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| in the 11th year of King Yazdegerd's reign, about 410 | King Yazdegerd has ordered the churches his fathers destroyed to be rebuilt, the prisoners freed, and the priests, the leaders and all the holy covenant to go about freely and without fear. | Synod of Isaac | `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` | 16155-16166 | "toute la sainte alliance" |
| date unknown | The acts say the king's grant came about in the time of Mar Isaac, bishop of Seleucia, through the work of the bishop Marutha and of the bishops of the Romans. They call Marutha the go-between of peace and concord between East and West. | Synod of Isaac | `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` | 16168-16169, 16226-16237 | "Mar Marouta" |
| at the feast of the Epiphany | The bishops reach the capital at the feast of the Epiphany, and King Yazdegerd orders Isaac and Marutha to gather them in the great church. Forty bishops accept the letter sent from the West: one bishop to a city, no longer two or three, and the feasts kept together. | Synod of Isaac | `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` | 16412-16422, 16519-16534 | "les évêques" |
| date unknown | The acts rank the see of Nisibis, Ephrem's old city, third, after Seleucia and Beit Laphat. Its bishop, Hosea, is a metropolitan, a bishop over the bishops of a region, and he signs the acts. | Synod of Isaac | `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` | 17724-17727, 17746, 17861 | "Osée, év. de Nisibe" |
| 410 | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that at this council the church was put formally into the position of a recognized melet, a community the state tolerates under its own head, in the Persian kingdom. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 4810, 4836-4840 | "recognized" |
| 424 | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that a council under Dad-Ishu, the catholicos or head of the Church of the East, declared the church absolutely independent and its patriarch, a chief bishop, its supreme head. This declared, he says, an independence that already existed. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 6139-6140, 6199-6204, 6243-6247 | "absolutely independent" |
| date unknown | The acts of the synod of Dadisho rule that Eastern bishops may not complain before the Western patriarchs about their own patriarch. | Synod of Dadisho | `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` | 19310-19311 | "pourront se plaindre devant les patriarches occidentaux de leur patriarche" |

#### From about 488: Edessa's school of the Persians is closed, and a school opens at Nisibis

Witness: The Chronicle of Edessa and Barhadbeshabba, who wrote about 600; Wigram for the sweep

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| the year 800 of the Greeks, about 488 or 489 | The Chronicle of Edessa says the school of the Persians was eradicated from Edessa. | Chronicle of Edessa 73 | `chronicle-of-edessa_cowper.txt` | 189 | "the school of the Persians was eradicated from Edessa" |
| 489 | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that in 489 the emperor Zeno ordered the school of the Persians at Edessa dispersed and told the bishop of Edessa to purge his city of Nestorian venom. The church of the Empire, he says, turned its back on the church beyond the border. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 8212-8240 | "Nestorian venom" |
| date unknown | Barhadbeshabba says Barsauma calmed Narsai, who agreed to found a school at Nisibis. Many came to it, he writes, including most of the brothers from the school at Edessa. | Barhadbeshabba, Cause of the Foundation of the Schools | `barhadbeshabba_cause-de-la-fondation-des-ecoles-po4-syr-fra_scher1908.txt` | 20738-20743 | "qui voulut bien fonder une école à Nisibe" |
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that Bar-soma set up the destroyed university again at Nisibis under an able head, Narses, and that it became the nursery of patriarchs and bishops for later generations. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 8250-8258 | "the nursery of patriarchs and bishops" |

#### About 522 to 628: Edessa drives out those who reject the synod of Chalcedon, and the Syriac churches part over the person of Christ

Witness: The Chronicle of Edessa, John of Ephesus and the acts of the synods; Wigram for the sweep

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| July of the year 833 of the Greeks, about 522 | Paul, bishop of Edessa, who would not accept the synod of Chalcedon, leaves Edessa for exile, and Asclepius takes his place. | Chronicle of Edessa 89 | `chronicle-of-edessa_cowper.txt` | 221 | "And Paul departed from Edessa on Tammuz" |
| December of the year 834 of the Greeks, about 522 | Asclepius expels the Eastern monks, and the monks allied with them, because they did not consent to the synod of Chalcedon. | Chronicle of Edessa 90 | `chronicle-of-edessa_cowper.txt` | 223 | "because they did not consent to the synod of Chalcedon" |
| date unknown | John of Ephesus says James, that is Jacob Baradaeus, received the high priesthood of the city of Edessa, and Theodore that of Hirtha of the Saracens. | John of Ephesus, Lives of the Eastern Saints 49 | `john-of-ephesus_lives-of-the-eastern-saints_brooks1923.txt` | 26280-26282 | "that of the city of Edessa" |
| 585 | A synod of the Church of the East defends the books and teaching of Theodore of Mopsuestia against those who attacked him. Barhadbeshabba says that when Theodore's commentaries were put into Syriac and came to the assembly at Edessa, the teacher Cyoré had rest with all his disciples, and the saints studied the writings of the Interpreter. | Synod of Isho'yahb I, canon 2 | `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` | 26548-26550, 26570-26571, 26584-26585 | "Ann. 585" |
| 612 | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that in 612, after four years without a catholicos, an effort was made to win leave to elect one. In that year, he says, the church adopted a new formula of two natures, two qnumi and one parsopa, or person, in Christ. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 12289-12292, 13601-13603 | "two natures" |
| date unknown | A statement drawn up for the debate before the Persian king says that Severus and his disciples have left the foundation of the faith. They teach, it says, that Christ is one nature and one person. | Synodicon orientale, Appendix III | `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` | 39362-39365 | "ce sont Sévère et ses disciples" |
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that the Monophysites, those who hold that Christ has one nature, had a metropolitan consecrated for them and were thenceforward practically organized as a distinct melet, a community under its own head, in the Persian kingdom. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 12662-12665 | "a distinct melet" |

#### The 500s to 845: The Church of the East reaches India and China

Witness: Cosmas, a traveler; the stone at Xi'an, in Legge's English; the letter of the patriarch Timothy

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| date unknown | Cosmas, an Alexandrian traveler, writes that in the country called Male, where the pepper grows, there is a church, and at Calliana a bishop appointed from Persia. | Cosmas Indicopleustes, Christian Topography III | `cosmas-indicopleustes_christian-topography_mccrindle1897.txt` | 7208-7211 | "a bishop, who is appointed from Persia" |
| in the reign of the emperor T'ai Tsung, who ruled 627 to 649 | The stone says that in the reign of T'ai Tsung a man of the highest virtue called Olopun came from the kingdom of Ta Ts'in. | The Nestorian Monument, paragraph II.7 (Legge) | `legge_nestorian-monument-of-hsi-an-fu_trubner1888.txt` | 1008-1012 | "there was a man of the highest virtue called Olopun" |
| 781 | The stone was set up in the second year of the period Chien-chung, which Legge gives as 781, in the time of the priest Ning-shu, who had charge of the Illustrious Communities of the East. | The Nestorian Monument (Legge) | `legge_nestorian-monument-of-hsi-an-fu_trubner1888.txt` | 3444-3446 | "Erected in the second year of the period Chien-chung" |
| date unknown | The patriarch Timothy writes to the monks of Mar Maron that the addition "You were crucified for us" to the Thrice-Holy hymn is not used in the countries of the sunrise. He names the Indians, the Chinese, the Tibetans and the Turks among those under his see. | Timothy I, letter, in Mingana | `mingana_early-spread-of-christianity-in-india_mingana1926.txt` | 1685-1692 | "among the Indians, the Chinese, the Tibetans, the Turks" |
| the sixth year of Wu Tsung, 845 | An edict of the emperor Wu Tsung orders the men who teach the religions of foreign nations, those of Ta Ts'in among them, more than three thousand persons, to resume the ways of ordinary life. | The Nestorian Monument, lecture (Legge) | `legge_nestorian-monument-of-hsi-an-fu_trubner1888.txt` | 4264-4265, 4345-4350 | "amounting to more than 3,000 persons" |

#### The 630s and after: Both churches come under Arab rule

Witness: Michael the Syrian, patriarch of Antioch in the 1100s; Wigram for the sweep

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| the year 942 of the Greeks, about 630 | Michael the Syrian records that the patriarch Athanasius died and was laid in the monastery of the Garoumayé, and that John, his disciple, called of the Sedra, was ordained in his place. | Michael the Syrian, Chronicle XI | `michael-the-syrian_chronique-tome2-livres-viii-xi-fra_chabot1901.txt` | 32307-32311 | "on ordonna Jean" |
| in the fifth year of Omar | Michael says the Romans fought the Arabs on the river Yarmuk, were cut to pieces and abandoned the region. | Michael the Syrian, Chronicle XI.6 | `michael-the-syrian_chronique-tome2-livres-viii-xi-fra_chabot1901.txt` | 32415-32418 | "Les Romains furent cruellement mis en pièces" |
| date unknown | Michael says the patriarch John ordained Constantinus bishop for the faithful of Edessa, and that Amr, the emir of the Arabs, wrote to the patriarch John. | Michael the Syrian, Chronicle XI | `michael-the-syrian_chronique-tome2-livres-viii-xi-fra_chabot1901.txt` | 32754-32755, 32998 | "ordonna évêque,pour les fidèles d'Edesse, Constantinus" |
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that the Church of the East and the Jacobites each made terms with the Arab rulers. They kept the right to exist on payment of tribute and to keep their churches but not build new ones, and they were free of military service. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 15288-15299 | "the right to exist" |
| date unknown | Wigram, in An Introduction to the History of the Assyrian Church, summarizes that the Church of the East now became a melet, a community under its own head, in the Muslim state, separate from the church of Constantinople and from that of Antioch, and content to be so. [DMR] | Wigram, An Introduction to the History of the Assyrian Church | `wigram_introduction-to-the-history-of-the-assyrian-church-100-640_1910.txt` | 15327-15332 | "definitely separated" |

#### About 832 to 1256: Under the caliphs, the patriarchs of the East, and the West Syriac chroniclers

Witness: Bar Hebraeus, in the 1200s, for the Church of the East; Michael the Syrian, patriarch from the 1160s, for the West Syriac church

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| the year 238 of the Arabs, about 853 | Bar Hebraeus says Theodosius, from Beth Garmai, was ordained catholicos at Seleucia, on the second Sunday of the Lenten fast. | Bar Hebraeus, Chronicon Ecclesiasticum II | `barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt` | 10963-10968 | "Seleuciae ordinatus" |
| date unknown | A church law given under the name of the patriarch Theodosius tells the bishops of great provinces, China and India among them, to send the patriarch a letter of communion every sixth year. | Canon of Theodosius, in Assemani | `assemani_bibliotheca-orientalis-tomus3-pars2-de-syris-nestorianis-lat_1728.txt` | 34471, 34477-34485 | "Epifiopi" |
| the year 654 of the Arabs, about 1256 | Bar Hebraeus says the catholicos Sabrisho Bar Masihi, who had held the office thirty-one years, died on a Saturday, and that Makkikha, metropolitan of Nisibis, succeeded him. | Bar Hebraeus, Chronicon Ecclesiasticum II | `barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt` | 21141-21157 | "officio functus annis uno et triginta" |
| 1166 to 1199 | Michael the Syrian is patriarch of Antioch for the Syriac Orthodox church from 1166 to 1199. His chronicle names the older Syriac chronicles it draws on, marking where the chronicles of John of Asia and Zacharias the Rhetor begin. | Michael the Syrian, Chronicle | `michael-the-syrian_chronique-tome3-livres-xii-xxi-fra_chabot1905.txt` | 1 | "patriarche jacobite d'Antioche (1166-1199)" |
| in the late 1100s | Michael writes that the Maronites, a church of the Lebanese mountains, ordain a patriarch and bishops of their own from their monastery, and that they confess one will in Christ. | Michael the Syrian, Chronicle XI | `michael-the-syrian_chronique-tome2-livres-viii-xi-fra_chabot1901.txt` | 39339-39341 | "Ils ordonnent un patriarche et des évêques de leur couvent" |

#### About 1281 to 1317: A monk from China becomes catholicos under the Mongols, and Rabban Sawma travels to Rome

Witness: The History of Mar Yahballaha and Rabban Sawma, written soon after 1317, in Budge's English; Bar Hebraeus as Budge quotes him

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| the year 1592 of the Greeks, about 1281 | Bar Hebraeus says the catholicos Mar Denha died at Baghdad. Of two monks who had come from China by the command of Kublai Khan, one, Yahballaha, was then made catholicos, after a royal edict and the gathering of twenty-four bishops. | Bar Hebraeus, as quoted in Budge, The Monks of Kublai Khan | `yahballaha-sauma_monks-of-kublai-khan_budge1928.txt` | 2803-2839 | "they consecrated him Catholicus" |
| date unknown | Rabban Sawma, a monk of the Church of the East, tells the cardinals at Rome that the Mongols and the catholicos have sent him to the pope about the matter of Jerusalem, with letters. | The Monks of Kublai Khan, ch. 7 | `yahballaha-sauma_monks-of-kublai-khan_budge1928.txt` | 7149-7152 | "concerning the matter of Jerusalem" |
| date unknown | Sawma celebrates the Eucharist for the king of England, who takes communion. Back in Rome, Sawma receives it from the hand of the pope. | The Monks of Kublai Khan, ch. 7 | `yahballaha-sauma_monks-of-kublai-khan_budge1928.txt` | 7648-7651, 7855-7857 | "the king partook of the Sacrament" |
| the year 1629 of the Greeks, 13 November, 1317 | The history of the patriarchs by Sliba says Yahballaha III died on a Saturday, 13 November, and that his seat then stood empty three months and eight days. | Sliba ibn Yuhanna, Lives of the Patriarchs of the East | `amr-ibn-matta_de-patriarchis-nestorianorum-commentaria-pars-altera-ara-lat_gismondi1896-1897.txt` | 11219-11225 | "13 novembris" |
| 1301 | In Malabar, a scribe finishes a book for the church and names in it the patriarch Yahballaha, the Turk, as head of the Catholic Church of the East, and Jacob as bishop of the holy see of the Apostle Thomas. | Colophon of a Syriac book copied in Malabar, in Mingana | `mingana_early-spread-of-christianity-in-india_mingana1926.txt` | 3519-3535 | "Yahb Alaha V., the Turk" |

#### About 1317 to 1553: Wigram tells of Timur's ravages, bishops go out to India, and the patriarchate divides

Witness: Wigram, summarizing; the bishops of India, writing in 1504; Assemani, who lists the patriarchs

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| date unknown | Wigram, in The Assyrians and their Neighbours, summarizes that Timur's ravages desolated Mesopotamia and Adiabene and drove the Christians to the mountains of Hakkari. [DMR] | Wigram, The Assyrians and their Neighbours, synopsis of chapter VII | `wigram_assyrians-and-their-neighbours_1929.txt` | 358-362 | "Christians driven to the mountains of Hakkiari" |
| date unknown | He summarizes that the church lost all its outlying provinces and survived only in northern Iraq and Persia, with a hereditary patriarchate that divided in the sixteenth century into a mountain part and a plain part. [DMR] | Wigram, The Assyrians and their Neighbours, synopsis of chapter VII | `wigram_assyrians-and-their-neighbours_1929.txt` | 369-377 | "Hereditary patriarchate" |
| the year 1801 of Alexander, about 1490 | A history of the Indian bishops says three Christian men came from India to the catholicos, asking for bishops. He ordained two monks bishops, Thomas and John, and sent them to India with the Indians. | History of the bishops of India, in Mingana | `mingana_early-spread-of-christianity-in-india_mingana1926.txt` | 1797-1800, 1821-1826 | "three believing Christian men came from the remote countries of India" |
| Easter, the year 1815 of the Greeks, 1504 | Jacob, one of four bishops for India, writes that the catholicos Elijah ordained them in the monastery of Mar John the Egyptian, near Gazarta of Zabdai, on the second day of Easter. | Note of Jacob, bishop for India, in Mingana | `mingana_early-spread-of-christianity-in-india_mingana1926.txt` | 2057-2066 | "ordained the following bishops for India" |
| date unknown | The bishops write to the catholicos from Malabar that all the Christians there were greatly pleased with them, and they name the country Malabar. The history that goes with the letter says Elijah died before it reached him, and that Simon succeeded him. | Letter of the bishops of India, in Mingana | `mingana_early-spread-of-christianity-in-india_mingana1926.txt` | 1866-1868, 1894-1899, 1921-1926 | "greatly pleased with us" |
| 1552 to 1553 | Assemani writes that Simeon Bar-Mama, nephew of an earlier Simeon, seized the patriarchal seat in 1552, when the catholics asked the pope to give them the monk Sulaka as patriarch. Sulaka reached Rome on 18 November 1552, made his profession of faith on 20 February, and was proclaimed patriarch of the Chaldeans of Mosul by Pope Julius III on 9 April. | Assemani, Bibliotheca Orientalis III.1, list of the patriarchs of the East | `assemani_bibliotheca-orientalis-tomus3-pars1-de-scriptoribus-syris-nestorianis-lat_1725.txt` | 101042-101047, 101063-101076 | "Julio III" |
| date unknown | Wigram, in The Assyrians and their Neighbours, summarizes that from then on there were two lines of patriarchs of the East, the Shimun line in the mountains and the Elia line in the plain. [DMR] | Wigram, The Assyrians and their Neighbours | `wigram_assyrians-and-their-neighbours_1929.txt` | 7459-7461 | "Shimun" |

#### 1445 to 1516: The Maronites and Rome

Witness: Assemani, who prints the bull of 1445; the acts of the Fifth Lateran Council

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| 1445 | Assemani prints a bull of Pope Eugenius IV, dated 1445, given after the profession of faith of Timothy, metropolitan of the Chaldeans of Cyprus, and of Isaac, envoy of Elias, bishop of the Maronites in Cyprus. It orders that these peoples be called Chaldeans and no longer Nestorians, and that no one call their metropolitan, the Maronite bishop, or their clergy and peoples heretics. | Assemani, Bibliotheca Orientalis III.2 | `assemani_bibliotheca-orientalis-tomus3-pars2-de-syris-nestorianis-lat_1728.txt` | 29209-29216 | "Maronitarum" |
| 1516 | The acts of the Fifth Lateran Council record that the envoy of the patriarch of the Maronites of Mount Lebanon presented and read his mandate, and that obedience to the pope was given by the envoys. | Acts of the Fifth Lateran Council, in Mansi 32 | `mansi_sacrorum-conciliorum-collectio-tomus-32-1438-1549-lat_welter-facsimile1901.txt` | 63569-63571, 63581-63582 | "patriarche Maronitarum montis Libani" |

#### About 1681 to 1852: Rome receives the plain line, and the mountain line stays outside

Witness: Badger, an English churchman at Mosul, writing in 1852; Wigram for the sweep

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| 1681 | Badger writes that the pope made Yoosef, the first of that name, Patriarch of the Chaldeans at Diarbekir in 1681, a new division. Badger writes that missionaries from Rome had often tried to bring the two patriarchs of the old church, one seated at Mosul or Alkosh and the other at Kochanes, to acknowledge the pope. | Badger, The Nestorians and their Rituals, vol. 1 | `badger_nestorians-and-their-rituals-v1_1852.txt` | 7970-7972, 7989-7991 | "one of whom held his seat at Mosul or Alkosh" |
| 30 April | Hormizd, who later took the name Hanna and the rank of Mutran, writes in his autobiography that in 1778, the day after his uncle died of plague at Alkosh, he embraced all that the holy church believes and rejected all that she rejects. | Autobiography of Mutran Hanna, in Badger | `badger_nestorians-and-their-rituals-v1_1852.txt` | 8059-8060 | "So on the 30th of April I embraced all that the holy Church believes" |
| 1778 | Wigram, in The Assyrians and their Neighbours, summarizes that in 1778 the Elia line in Mosul made a final submission to the pope. [DMR] | Wigram, The Assyrians and their Neighbours | `wigram_assyrians-and-their-neighbours_1929.txt` | 7498-7500 | "in 1778, the Elia line in Mosul made a final and definite submission" |
| date unknown | Badger writes that the pope recognized Mutran Hanna as supreme head over all the Chaldeans, let him use a seal of office and act as patriarch if he admitted none of his relations to office, and later sent him a pallium. Badger judges this ended the old order of passing the patriarchate within a family. | Badger, The Nestorians and their Rituals, vol. 1 | `badger_nestorians-and-their-rituals-v1_1852.txt` | 8645-8650, 8749-8753, 8755-8760 | "supreme head over all the Chaldeans" |

#### 1599 to 1847: Malabar: Portugal and Rome press the Thomas Christians, and they take two roads

Witness: The acts of the Synod of Diamper; the community's own papers of 1787 and its own history, printed in 1873

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| at the Synod of Diamper, 1599 | A Portuguese book of 1606 says that, as the synod of Diamper ended, priests said with great feeling that they would no longer name their Patriarch of Babylon, who had governed them so many years, in the service or at Mass. | Gouvea, Jornada do Arcebispo de Goa | `gouvea_jornada-do-arcebispo-de-goa-por_1606.txt` | 10194-10197 | "noffo Patriarcha de Babylonia" |
| 1599 | The decrees of the Synod of Diamper forbid the church to acknowledge the Patriarch of Babylon or any head but the pope, on pain of excommunication. The Patriarchs of Babylon, the decree says, are Nestorians, heads of a cursed sect. | Synod of Diamper, in Hough | `hough_history-of-christianity-in-india-v2_1839.txt` | 31641-31643, 31663-31665 | "FORBIDS THE ACKNOWLEDGING OF THE PATRIARCH OF BABYLON" |
| 1599 | The synod condemns many Syriac books of the diocese, which it says were written by Nestorian heretics and other sects, forbids all Christians to read them, and commands that they be destroyed. | Synod of Diamper, in Hough | `hough_history-of-christianity-in-india-v2_1839.txt` | 31939-31940, 31948-31951 | "COMMANDS THAT THEY BE DESTROYED" |
| 1653 | The people of the hill country gather in the church and swear on the Gospels, before a crucifix on the altar, never again to acknowledge the Jesuit archbishop, Francesco Garzia, as their prelate. An Italian Carmelite writes this down in 1666. | Sebastiani, Prima speditione all'Indie Orientali | `sebastiani_prima-speditione-indie-orientali-ita_1666.txt` | 663-666 | "giurarono" |
| 1665 | The community's own history says that in 1665, by the direction of Ignatius of Antioch, Mar Gregorius arrived in Malabar, and that by the laying on of his hands Mar Thomas the Great was lawfully consecrated, having been only nominated before. | Abstract of a brief history of the Syrians in Malabar, in Whitehouse | `whitehouse_lingerings-of-light-in-a-dark-land_1873.txt` | 19232-19234 | "was lawfully consecrated" |
| date unknown | The community's own history, printed in 1873, says another Carmelite bishop came, sent by the pope, who used flattering words and bribes to deceive them. Later called the Bishop of Verapoly, he governed the followers of an earlier bishop, and from then on the pope regularly sent bishops to Verapoly. | Abstract of a brief history of the Syrians in Malabar, in Whitehouse | `whitehouse_lingerings-of-light-in-a-dark-land_1873.txt` | 19221-19227 | "the Bishop of Verapoly" |
| 1685 | Philipos, a priest of Kottayam, writes that in 1685, when Mar Evanious came, those who left Rome through him were called the New Party, and those who still clung to Rome the Old Party. | Philipos, The Syrian Christians of Malabar | `philipos_syrian-christians-of-malabar_howard1869.txt` | 2184-2190 | "Poothenkoorkar" |
| 1708 | The community's own history says that in 1708, by the direction of Mar Alea, Gabriel, a Nestorian bishop, arrived. He taught that the Messiah has two natures and two substances, which caused much dispute, and some Syrians and Roman Catholics joined him. | Abstract of a brief history of the Syrians in Malabar, in Whitehouse | `whitehouse_lingerings-of-light-in-a-dark-land_1873.txt` | 19247-19250 | "In 1708, by the direction of Mar Alea" |
| 1 February 1787 | The Church people of Malankara, gathered in the large church at Angamaly, write that their forefathers received the faith from the apostle Thomas and were ruled by Chaldaic Syrian bishops until the metropolitan Mar Abraham died in 1596. | The Angamaly document of 1787, in Whitehouse | `whitehouse_lingerings-of-light-in-a-dark-land_1873.txt` | 19286-19297 | "Chaldaic Syrian Bishops ruled over us" |
| 1 February 1787 | The Angamaly document of 1787 says the Paulists, as it calls the Jesuits, stopped other Syrians from coming and oppressed the people. | The Angamaly document of 1787, in Whitehouse | `whitehouse_lingerings-of-light-in-a-dark-land_1873.txt` | 19299-19301 | "oppressed our people" |
| 1 February 1787 | The Angamaly document of 1787 says the community's forefathers assembled at Muttancherry and swore that neither they nor their descendants would ever have anything to do with the Paulists. | The Angamaly document of 1787, in Whitehouse | `whitehouse_lingerings-of-light-in-a-dark-land_1873.txt` | 19303-19305 | "should ever have anything to do with the Paulists" |
| 1 February 1787 | The Angamaly document of 1787 says that in future the church will have no bishop but from among its own people. Representatives of eighty-four churches sign it. | The Angamaly document of 1787, in Whitehouse | `whitehouse_lingerings-of-light-in-a-dark-land_1873.txt` | 19380-19383, 19407-19409 | "we will have no Bishop but from among ourselves" |
| May 1847 | The patriarch of Antioch writes that his predecessor Elias consecrated Mar Koorillos and sent him to India to expel Matthew, whom he calls an impostor and a heretic, and to keep from him all the flock of Mar Thomas. | The Patriarch's letter of May 1847, in Philipos | `philipos_syrian-christians-of-malabar_howard1869.txt` | 2562-2582, 2590-2595 | "keep from him all the flock of Mar Thomas" |

#### About 1886 to 1915: Missions, a turn to Russia, and the war

Witness: Two members of the Archbishop of Canterbury's mission, writing in 1892; Wigram, who later led it; Naayem, a priest of Urfa

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| before 1892 | Maclean and Browne write that the Archbishop of Canterbury's Assyrian Mission was sent at the repeated request of the people themselves, to help them restore their own old church, not to draw them away from it. | Maclean and Browne, The Catholicos of the East and his People, preface | `maclean-browne_catholicos-of-the-east-and-his-people_1892.txt` | 210-216 | "at the repeated request of the people" |
| before 1892 | Maclean and Browne list Mar Shimun as Patriarch and Catholicos of the East, who lives at Qudshanis. | Maclean and Browne, The Catholicos of the East and his People | `maclean-browne_catholicos-of-the-east-and-his-people_1892.txt` | 9509-9511 | "Patriarch and Catholicos of the East" |
| 1896 | Wigram, in The Assyrians and their Neighbours, summarizes that in 1896 the part of the church living in Persia submitted to a mission sent to educate them by the Russian Orthodox church. [DMR] | Wigram, The Assyrians and their Neighbours | `wigram_assyrians-and-their-neighbours_1929.txt` | 8064-8067 | "In the year 1896" |
| September 1915 | Wigram, in The Assyrians and their Neighbours, summarizes that in September 1915, with the Turks blockading their mountain plateau, the patriarch Mar Shimun went down to Urmi to ask the Russian commander for the promised help. He was told none could come, and went back to his people. [DMR] | Wigram, The Assyrians and their Neighbours | `wigram_assyrians-and-their-neighbours_1929.txt` | 9764-9795 | "Mar Shimun refused to" |
| 1915 | Naayem, a Chaldean priest of Urfa, the ancient Edessa, writes that early in 1915 he was in his parish at Urfa, and that the faces of the Turks changed and became more threatening. He puts the number of Christians wiped out in the two years of the deportations at two million. | Naayem, Shall This Nation Die? | `naayem_shall-this-nation-die_1921.txt` | 785-800, 4218-4222 | "At the commencement of the Spring of 1915" |

#### 1915 to today: Exile and diaspora, and the thin record

Witness: The tree's own entries; no source on this stretch was opened for this card

| When | Line | Work | File | Lines | Quote |
|---|---|---|---|---|---|
| 1933 and 1959 | The tree's entry says the Syriac Orthodox patriarchate moved to Homs in 1933 and then to Damascus in 1959. | The tree's entry, The Sayfo & the Syriac Diaspora (census, field why) | - | - | (census text) |
| 1975 | The entry says Mar Shimun XXIII, patriarch of the Assyrian Church of the East, was assassinated in 1975, and that in 1994 that church and Rome signed a Common Christological Declaration. | The tree's entry, The Sayfo & the Syriac Diaspora (census, field why) | - | - | (census text) |
| 1912 to 1995 | The entry for the Malankara churches says that in 1912 a patriarch consecrated a Catholicos for Malankara, dividing the Thomas Christian community into an independent Orthodox church and a Jacobite church loyal to Antioch. A reunion in 1958 lasted until 1975, and the dispute reached India's Supreme Court in 1995. | The tree's entry, The Malankara Churches (census, field why) | - | - | (census text) |

Notes on dates, and the notes the lines carry, are in the layout file under each line's `note`. Counting from the era of the Greeks (October 312 BC): year N falls in AD N minus 312 for the months October to December and N minus 311 for January to September. Applied to the Chronicle of Edessa: 465 in July (154), 513 in November (201), 649 (337 or 338, month not given), 684 in June (373), 800 (488 or 489, month not given; Wigram 489), 833 in July and 834 in December (522), and to Bar Hebraeus as Budge quotes him, 1592 in Shebat (1281), and to Sliba, 1629 in November (1317). The Doctrine of Addai's 343 and Eusebius's 340 are not converted. Arab-year dates in Bar Hebraeus are given as the Latin editors give them, and the card says so.

### influential

Option A: each entry rests on a held source (named with lines), a historian's summary on the approved list (marked), or a census link with its confidence (the edge id). Years follow the date rule. Ids are census movement ids where one exists. Ids with no census movement: `aphrahat` (a `people` name on `syriac-edessa-nisibis`), `michael-the-syrian` and `bar-hebraeus` (`author` ids on `syriac-renaissance`), `yahballaha-iii`, `aleixo-de-menezes` (a `people` name on the Diamper entry), `yohannan-hormizd` (a `people` name on `church-of-the-east-three-patriarchates`), `mar-shimun-xxi`; `bardaisan-of-edessa` is a census movement on lane 80.

| Kind | Id | Years | Why | Reference |
|---|---|---|---|---|
| tradition | `syriac-edessa-nisibis` | about 201 to about 410 | Edessa and Nisibis are where the river first shows dated Christian life: the flood that destroyed the Christians' church at Edessa, Aphrahat's letters to the vowed, Ephrem's hymns, and the synod of 410. Wigram calls Edessa the nursing mother of the Church of the East. | Chronicle of Edessa 8, line 53; Wigram, An Introduction to the History of the Assyrian Church (1910), lines 1275-1292 (Dominant Modern Reconstruction) |
| tradition | `persian-church-of-the-east-early` | 410 to 424 | Wigram summarizes that the synod of 410 put the church into the position of a recognized community under its own head, and that the council of 424 declared it independent. | Wigram, 1910, lines 4836-4840 and 6199-6204 (Dominant Modern Reconstruction); the tree's link persian-church-of-the-east-early--the-church-of-the-east-under-persia, Documented |
| tradition | `the-church-of-the-east-under-persia` | 424 to the Arab conquest | The acts of its synods survive in one collection, and Wigram summarizes that the school at Nisibis became the nursery of its patriarchs and bishops. | Wigram, 1910, lines 8250-8258 (Dominant Modern Reconstruction); the tree's link antiochene-exegetical-christianity-chrysostom-ce--the-church-of-the-east-under-persia, Documented |
| tradition | `syriac-orthodox-west-syriac-christianity` | about 522 to the Arab conquest | The Chronicle of Edessa records its bishop who would not accept the synod of Chalcedon sent into exile and the monks who refused it driven out; Wigram says the Monophysites in Persia became practically a distinct community. | Chronicle of Edessa 89-90, lines 221 and 223; Wigram, 1910, lines 12662-12665 (Dominant Modern Reconstruction); the tree's link byzantine-imperial-church-justinianic--syriac-orthodox-west-syriac-christianity, Documented |
| tradition | `syriac-orthodox-under-islam` | from about 630 | Michael the Syrian records the line of its patriarchs running on across the Arab conquest. | Michael the Syrian, Chronicle XI, lines 32307-32311; the tree's link syriac-orthodox-west-syriac-christianity--syriac-orthodox-under-islam, Documented |
| tradition | `the-church-of-the-east-on-the-silk-road` | in the reign of T'ai Tsung to 845 | The stone at Xi'an tells of Olopun's coming in the reign of T'ai Tsung, and an edict of 845 orders the foreign teachers, those of Ta Ts'in among them, back to ordinary life. | Legge, The Nestorian Monument, lines 1008-1012 and 4345-4350 |
| tradition | `syriac-renaissance` | 1166 to 1199 | Michael the Syrian was patriarch of Antioch for the Syriac Orthodox church in these years, and his chronicle names the older Syriac chronicles it draws on. | Michael the Syrian, Chronicle, vol. 3, line 1, and vol. 2, line 2169; the tree's link syriac-orthodox-west-syriac-christianity--syriac-renaissance, Documented |
| tradition | `maronite-christianity` | late 1100s | Michael the Syrian writes that the Maronites, a church of the Lebanese mountains, ordain a patriarch and bishops of their own. | Michael the Syrian, Chronicle XI, lines 39339-39341; the tree's link maronite-christianity--maronite-christianity-era-6, Documented |
| tradition | `maronite-christianity-era-6` | 1445 to 1516 | Assemani prints a bull of 1445 about the Maronites of Cyprus, and the acts of the Fifth Lateran Council record the obedience given in the name of the Maronite patriarch of Mount Lebanon. | Assemani, Bibliotheca Orientalis III.2, lines 29209-29216; Mansi 32, lines 63569-63571 and 63581-63582; the tree's link latin-papal-church-avignon-to-lateran-v--maronite-christianity-era-6, Documented |
| tradition | `church-of-the-east-under-the-mongols` | about 1281 to 1317 | The history of Yahballaha and Rabban Sawma tells of a Church of the East catholicos raised under Mongol rule and of Sawma's journey to Rome. | The Monks of Kublai Khan, lines 2803-2839 and 7149-7152; the tree's link church-of-the-east-under-the-mongols--latin-papal-church-gregorian, Documented |
| tradition | `church-of-the-east-timur-to-hakkari` | about 1317 to 1552 | Wigram summarizes that Timur's ravages drove the Christians of Mesopotamia into the mountains of Hakkari and left the church only in northern Iraq and Persia. | Wigram, The Assyrians and their Neighbours (1929), lines 358-377 (Dominant Modern Reconstruction); the tree's link church-of-the-east-under-the-mongols--church-of-the-east-timur-to-hakkari, Documented |
| tradition | `church-of-the-east-schism-of-1552` | 1552 to 1553 | The patriarchate divided: Assemani writes that Simeon Bar-Mama took the seat while Sulaka went to Rome and was proclaimed patriarch there, and Wigram says two lines of patriarchs followed. | Assemani, Bibliotheca Orientalis III.1, lines 101042-101076; Wigram, 1929, lines 7459-7461 (Dominant Modern Reconstruction); the tree's link church-of-the-east-timur-to-hakkari--church-of-the-east-schism-of-1552, Documented |
| tradition | `st-thomas-christians-1300-1517` | 1301 to 1504 | A book copied in Malabar in 1301 names the patriarch of the Church of the East and its metropolitan of the see of St Thomas, and the patriarchs sent bishops to India about 1490 and in 1504. | Mingana, lines 3519-3535, 1797-1800 and 2057-2066; the tree's link church-of-the-east-timur-to-hakkari--st-thomas-christians-1300-1517, Documented |
| tradition | `st-thomas-christians-under-portuguese-pressure-d` | 1599 to 1653 | The Synod of Diamper in 1599 forbade the church to acknowledge the Patriarch of Babylon and ordered its Syriac books destroyed, and the people of the hill country later swore never again to accept the Jesuit archbishop. | Hough, lines 31641-31643 and 31939-31940; Sebastiani, lines 567-570 and 663-666; the tree's link the-tridentine-church--st-thomas-christians-under-portuguese-pressure-d, Documented |
| tradition | `st-thomas-christians-two-obediences` | 1665 to 1787 | The community's own history says Mar Thomas the Great was consecrated in 1665 and a Carmelite bishop of Verapoly came from Rome. In 1787 the Church people of Malankara wrote that in future they would have no bishop but from among themselves. | Whitehouse, lines 19232-19234, 19221-19227 and 19380-19383; the tree's link st-thomas-christians-under-portuguese-pressure-d--st-thomas-christians-two-obediences, Documented |
| tradition | `church-of-the-east-three-patriarchates` | 1681 to 1778 | Badger writes that the pope made a patriarch of the Chaldeans at Diarbekir in 1681, and Wigram says that in 1778 the Elia line at Mosul made its final submission to the pope. | Badger, lines 7989-7991; Wigram, 1929, lines 7498-7500 (Dominant Modern Reconstruction); the tree's link church-of-the-east-schism-of-1552--church-of-the-east-three-patriarchates, Widely Accepted |
| tradition | `church-of-the-east-chaldean-consolidation` | 1886 to 1896 | Two members of the Archbishop of Canterbury's Assyrian Mission describe it as sent at the people's own request to help restore their old church, and Wigram says that in 1896 the part of the church in Persia submitted to a Russian Orthodox mission. | Maclean and Browne, lines 210-216; Wigram, 1929, lines 8064-8067 (Dominant Modern Reconstruction); the tree's link church-of-the-east-chaldean-consolidation--victorian-church-of-england, Documented |
| tradition | `the-sayfo-and-the-syriac-diaspora` | 1915 to today | Wigram writes that in 1915 the Assyrians of the mountains, driven from their valleys and blockaded, asked the Russians in vain for help, and Naayem counts two million Christians wiped out in 1915 and 1916; the tree's entry carries the Syriac Orthodox and Church of the East communities, mostly in exile, to the present. | Wigram, 1929, lines 9764-9795 (Dominant Modern Reconstruction); Naayem, lines 4218-4222; the tree's link church-of-the-east-chaldean-consolidation--the-sayfo-and-the-syriac-diaspora, Widely Accepted |
| tradition | `the-malankara-churches-orthodox-and-jacobite` | 1912 to today | The tree's entry says the St Thomas Christian community divided in 1912 into an independent Orthodox church and a Jacobite church loyal to Antioch, and that both litigated in India's Supreme Court, in 2017 again. | The tree's entry the-malankara-churches-orthodox-and-jacobite, fields why and livingEvidence; the tree's link st-thomas-christians-under-portuguese-pressure-d--the-malankara-churches-orthodox-and-jacobite, Widely Accepted |
| person | `bardaisan-of-edessa` | about 154 | Eusebius calls him a most able man and a most skillful disputant in Syriac who wrote dialogues against the followers of Marcion; the tree's link says Ephrem complained that he fashioned hymns and joined them with tunes. | Eusebius, Church History IV.30.1, lines 26525-26527; the tree's link bardaisanite-current--syriac-edessa-nisibis, Documented |
| person | `tatian` | about 172 | Irenaeus says he left the church and made up a teaching of his own, and Edessa's founding story pictures a crowd reading his Diatessaron. | Irenaeus, Against Heresies I.28.1, lines 33664-33668; Doctrine of Addai, line 65 |
| person | `aphrahat` | about 336 to about 344 | A teacher in Persia who wrote twenty-two letters, to the vowed among others, in years when, he writes, many confessed their faith and were killed. | Aphrahat, Demonstration XXII.25, lines 28554-28561, and XXI.23, lines 27988-27991; the tree's entry for syriac-edessa-nisibis lists him among its people |
| person | `ephrem-the-syrian` | to about 373 | Sozomen says he wrote hymns in the church's teaching to the tunes of Harmonius's songs, and that from then on the Syrians sang his hymns. Wigram says the college at Edessa owed its foundation to him. | Sozomen, Church History III.16, lines 32085-32103; Wigram, 1910, lines 7315-7331 (Dominant Modern Reconstruction) |
| person | `narsai` | about 488 to about 500 | Barhadbeshabba says Narsai agreed to found a school at Nisibis, and many came to it from Edessa. | Barhadbeshabba, Cause of the Foundation of the Schools, lines 20738-20743 |
| person | `barsauma-of-nisibis` | about 488 to about 500 | Wigram summarizes that Bar-soma set up the destroyed university again at Nisibis. | Wigram, 1910, lines 8250-8258 (Dominant Modern Reconstruction) |
| person | `jacob-baradaeus` | after 522 | John of Ephesus says James, who is Jacob Baradaeus, received the high priesthood of the city of Edessa. | John of Ephesus, Lives of the Eastern Saints 49, lines 26280-26282 |
| person | `alopen` | in the reign of T'ai Tsung | The stone at Xi'an names Olopun, the census's Alopen, as the man of the highest virtue who came from Ta Ts'in. | The Nestorian Monument, lines 1008-1012 |
| person | `timothy-i-of-baghdad` | Mingana gives 779 to 823 | His letter names the Indians, the Chinese, the Tibetans and the Turks among the peoples under his see. | Mingana, lines 1685-1692 (Dominant Modern Reconstruction for the years) |
| person | `michael-the-syrian` | 1166 to 1199 | Patriarch of Antioch for the Syriac Orthodox church; his chronicle carries the older Syriac chronicles forward. | Michael the Syrian, Chronicle, vol. 3, line 1, and vol. 2, line 2169 |
| person | `bar-hebraeus` | the 1200s | His church history lists the catholicoi of the East; the card's lines for 853 and 1256 come from it. | Bar Hebraeus, Chronicon Ecclesiasticum II, lines 10963-10968 and 21141-21157 |
| person | `yahballaha-iii` | about 1281 to 1317 | A monk from China, made catholicos after a royal edict, who led the Church of the East until his death in 1317. | The Monks of Kublai Khan, lines 2803-2839; Sliba, lines 11219-11225 |
| person | `aleixo-de-menezes` | 1599 | The archbishop of Goa who held the Synod of Diamper. | Synod of Diamper, in Hough, lines 31641-31643 and 31939-31940; the tree's link the-tridentine-church--st-thomas-christians-under-portuguese-pressure-d, Documented |
| person | `yohannan-hormizd` | the 1700s | Writes of embracing what the holy church believes on 30 April, as the Elia line at Mosul turned to Rome. | Badger, lines 8048-8060; Wigram, 1929, lines 7498-7500 (Dominant Modern Reconstruction) |
| person | `mar-shimun-xxi` | September 1915 | Wigram says he went down to Urmi to ask the Russian commander for the promised help for his people on the mountains, and went back to them. | Wigram, 1929, lines 9764-9795 (Dominant Modern Reconstruction) |

Left out on purpose: traditions and people the lane lists but that no held source, historian or census link here says mattered to the river's course, among them Zachariah Rhetor, Joshua the Stylite, Severus of Antioch, Philoxenus, Babai the Great, Mar Aba I, Henana, Barhadbeshabba as a person, Thomas of Marga, Adam (Jingjing), al-Baladhuri, Moses bar Kepha and Elias of Nisibis. Their entries are on the page by era without this card's help. Option A allows a short list; this one is long because the river is.

### legacy

| Item | Work | File | Line | Quote |
|---|---|---|---|---|
| Theodoret found over two hundred copies in his churches, put them away, brought in the four Gospels | Theodoret, Compendium I.20 | `theodoret_opera-omnia-t4-haereticarum-fabularum-compendium-pg83-grc-lat_migne1864.txt` | 29735-29741 | "πλείους f| διακοσίας βίόλους τοιαύτας ἐν ταῖς παρ᾽ ἡμῖν ἐκκλησίαις τέτιμημένας" (scan text, OCR errors as printed) |
| An Arabic copy names itself the Gospel Tatianus compiled | The Arabic Diatessaron, subscription | `anf09_gospel-of-peter-diatessaron-origen-commentaries.xml` | 10422-10429 | "Here endeth the Gospel which Tatianus compiled and named Diatessaron" |
| Syriac Orthodox and Church of the East live on, mostly in exile; patriarch at Damascus | census `the-sayfo-and-the-syriac-diaspora` `why` and `syriac-renaissance` `legacy` | - | - | "the Syriac Orthodox patriarchate moved to Homs in 1933 and then Damascus in 1959"; "with its patriarch now in Damascus" |
| Malankara parties in the Supreme Court in 2017; Maronite patriarchate statement April 2025 | census `livingEvidence` of the two entries | - | - | "Supreme Court of India, K.S. Varghese v. St Peter's and St Paul's Syrian Orthodox Church (3 Jul 2017)"; "Circular 25-51, Patriarch Rai statement ... (22 April 2025)" |

### uncertain

| Item | Evidence |
|---|---|
| How it began. Eusebius says Thomas sent Thaddeus to Edessa, and he gives the king's letter to Jesus and Jesus'... | Eusebius I.13.4-5, lines 9480-9500; Doctrine of Addai lines 23-29. |
| The year of the founding story. Eusebius's copy ends with the three hundred and fortieth year and does not nam... | EUS 9771-9772 ("the three hundred and fortieth year"); ADD 25 ("three hundred and forty and third year of the kingdom of the Greeks ... Tiberius"). |
| How early the church reached Persia. Wigram, who trusts a sixth-century history of the bishops of Adiabene, fi... | Wigram 1910 lines 1275-1292, 1334-1351, 1370-1381, 1414-1423; Labourt 1904 lines 1687-1696. |
| The year of the flood. The Chronicle of Edessa sets it in November of the year 513 of the Greeks, which is 201... | CHR 53; CHR line 272 ("8. Dionysius places this flood in A.D. 216."). The earlier draft's "202" is dropped: see Flags. |
| When Bardaisan lived. The Chronicle of Edessa gives his birth in the year 465 of the Greeks. A note in the fi... | CHR 49; CHR line 268 ("famous or flourished in the year 479"). |
| Where Tatian taught. Only Epiphanius, writing about two centuries later, says he crossed to the East and set u... | EPI lines 15997-16002. |
| Where the Diatessaron was read. Only Edessa's late founding story, the Doctrine of Addai, pictures Edessa's pe... | ADD lines 65 and 219. |
| Why the king of Persia turned on the Christians. Sozomen says the Magi were angered when the Christians grew i... | Sozomen II.9, lines 28873-28899; Braun lines 1575-1578. |
| Why the Persian king changed course in 410. The acts of the synod say his grant came about in the time of Isaa... | Synod of Isaac lines 16168-16169, 16226-16237; Socrates VII.8 lines 19135-19141, 19174-19176. |
| The year of the election of Yahballaha. Bar Hebraeus, as Budge quotes him, gives the year 1592 of the Greeks, ... | BUD lines 2803-2805 ("In the year 1592 of the Greeks (A.D. 1280)"); Mingana line 3528 ("Mar Yahb Alaha V., the Turk"); census names the patriarch Yahballaha III. |
| Which line came from Sulaka. Wigram calls the mountain line the Shimun line and the plain line the Elia line. ... | W29 lines 7459-7461; census `church-of-the-east-schism-of-1552` `legacy` ("their histories disagree about which line is which"). |
| Whose voice tells the later centuries. After about 1300 the held record of the Church of the East comes mostly... | Census `church-of-the-east-three-patriarchates` `sourcing` ("The evidence is thin. Most texts come from outside the mountain church"); the candidates page ("no pre-1931 inside voice for the Church of the East was found"). |
| The thin record. The sources held here say little of the churches of this river between about 201 and 312, and... | Census `syriac-orthodox-west-syriac-christianity` `livingEvidence` ("no entry covers 1300 to 1915"); `the-sayfo-and-the-syriac-diaspora` `relationsSummary` ("a silence Syriac communities experienced as erasure"); `st-thomas-christians-of-india` `sourcing` ("THIN for inside voice in every pre-1500 window: copper plates, epigraphy, liturgy, travelers' notices"); `st-thomas-christians-of-india` `why` (the copper plates, unopened here). |

### briefSources and modernWorks

Each `briefSources` file exists under `cic/texts/` (`ls` checked) and is cited at lines above. `modernWorks` notes say what each work covers, never what it argues. Held, used: Wigram 1910 and 1929, Labourt 1904, Mingana 1926, Legge 1888. Public domain, not held, not opened: Wright 1894, Rae 1892, Burkitt 1904, Saeki 1916, Fortescue 1913. In copyright, not opened and never quoted: Atiya 1968, Baum and Winkler 2003, Wilmshurst 2011, Moffett 1992, Barsoum 2003, Mundadan 1984, Joseph 2000. Mar Aprem is named on the candidates page for the Church of the East in India and the twentieth century but has no single work named there, so it is not listed.

## Flags for Mark

Nothing here is changed in a live file or carried into the card as fact. Quotes are the live words, with the place and the held line.

### 1. Figures a held source names that the card leaves unnamed

| Figure | In the card | Held line |
|---|---|---|
| The Roman emperor who gives up Nisibis | "The new Roman emperor" | Socrates III.22, lines 11679-11680: "accepted the imperial dignity" (no name in these lines) |
| The Roman emperor in the charge against Symeon | "the Roman emperor" | Sozomen II.9, lines 28889-28890: "a friend of the Cæsar of the Romans" |
| The king of England | "the king of England" | The Monks of Kublai Khan, lines 7648-7651: "the king commanded Rabban Sawma to celebrate the Eucharist" (no name) |
| The pope who gives Sawma communion | "the pope" | same file, lines 7855-7857: "MAR PAPA" (no name; the census names Nicholas IV) |
| The Russian commander at Urmi | "the Russian commander" | Wigram 1929, lines 9779-9782: "the Russian commander of that city" |
| The scribes of Edessa and the keepers of the archives | "The city's scribes ... the keepers of the archives" | Chronicle of Edessa 8, line 59: named there as Mar Yahab Bar Shemesh, Kajuma Bar Magartat, Bar Din and Bulid; the card gives them by role |
| The two Uighur monks from China | "one, Yahballaha" | Budge, lines 2817-2826: "two Uightir monks came from China" |

Figures the card names that have no entry on this lane of the tree (each is named in the held line cited): Abgar, Tobias, Aggai, Palut, Abshelama, Serapion, Zephyrinus (Doctrine of Addai, lines 29, 75, 87-89); Symeon and Shapur (Sozomen II.9, lines 28887-28891); Isaac, Marutha, Yazdegerd, Hosea (Synod of Isaac, lines 16155-16169, 17746); Dad-Ishu, Papa, Adai, Pqida, Mshikha-Zkha, Zeno, Narses (Wigram 1910, lines 6139, 1349, 1378-1381, 1372, 8215, 8251); Asclepius and Paul of Edessa (Chronicle of Edessa, line 221); Theodore of Mopsuestia and Cyoré (Barhadbeshabba, lines 20547-20548); Athanasius, John of the Sedra, Constantinus, Amr (Michael, lines 32307-32311, 32754-32755, 32998); Ning-shu, T'ai Tsung, Wu Tsung (Legge, lines 3444-3445, 1008-1010, 4264); Theodosius, Sabrisho Bar Masihi, Makkikha (Bar Hebraeus, lines 10963-10968, 21141-21157); Mar Denha, Kublai Khan, Rabban Sawma (Budge, lines 2805, 2818, 7149); Simeon Bar-Mama, Sulaka, Julius III (Assemani, lines 101042-101076); Eugenius IV, Timothy and Isaac of Elias (Assemani, lines 29206-29212); Elijah, Simon, Thomas, John, Jacob, Yahb Alaha, Dinha (Mingana, lines 1797-1826, 2057-2066); Yoosef and Innocent XI (Badger, lines 7989-7991); Hormizd, called Hanna (Badger, lines 8059, 8072-8074); Francesco Garzia (Sebastiani, lines 666-667); Mar Gregorius, Ignatius of Antioch, Mar Thomas the Great, Mar Alea, Gabriel, Mar Abraham (Whitehouse, lines 19232-19234, 19247, 19296); Mar Evanious (Philipos, lines 2184-2185); Matthew, Mar Koorillos, Elias (Philipos, lines 2562-2593); Mar Shimun (Maclean and Browne, lines 9509-9511). The page may show these as plain names; none is a link.

### 2. Inferences in the card or its notes that no held line supports

- Year 1653 for the oath of the hill country. Sebastiani, lines 567-570 and 663-666, gives the oath and the Jesuit prelate Francesco Garzia but no year, and the year is nowhere in the Sebastiani file's text (only in the Library's content note). The census edge `st-thomas-christians-under-portuguese-pressure-d--the-society-of-jesus` is Documented and gives 1653, but cites only lines 663-666. The card line now reads "date unknown", and its note names the tree's link as the source of 1653.
- Year 1516 for the Maronite obedience at the Fifth Lateran Council: held, so not a flag. The acts date the session at which the mandate is read to 19 December 1516 (Mansi 32, lines 63557-63558: "Undecima sessio inchoatur decimanona Decembris 1516"), and the card line cites those lines.
- Year 1886 for the start of the Archbishop of Canterbury's mission. Maclean and Browne's preface (lines 205-216) gives no year; the census entry `church-of-the-east-chaldean-consolidation` says 1886, and no held line gives it (the years 1886-91 are only in the Library's content note on the book). The card's period now reads "Before 1892 to 1915", the tradition's years "before 1892 to 1896", and the line's note says the tree's entry dates the mission from 1886.
- Year 1778 for Hormizd's turn to Rome: held, so not a flag. Badger, lines 8048-8050: "when in 1778 a plague broke out in the village of Alkosh, and many persons died, among whom was my uncle, who departed this life on the 29th of April"; line 8059: "So on the 30th of April I embraced". The census `church-of-the-east-three-patriarchates` `why` (the patriarch of the plain died of plague, and the next day his nephew Hormizd turned to Rome) is held, except that these lines call him "my uncle" without saying patriarch. Wigram 1929, line 7498, dates the Elia line's final submission to the same year. The card line now reads "30 April 1778" and cites lines 8048-8060 and 8072-8074.
- Years in Mingana's brackets. The card uses Mingana's own printed years for Timothy ("779-823", line 1685), the bishops of 1490 and 1504 ("a.D. 1490", "a.D. 1504", lines 1798 and 2066) and the colophon ("A.D. 1301", line 3520) and says so in each note. The same year-in-brackets habit is Budge's for Bar Hebraeus ("A.D. 1280", line 2805), and the card counts 1281 from the month Shebat instead.
- T'ai Tsung's reign "627 to 649" is Legge's bracket (line 1008). The year 635 for Olopun's arrival, which the census uses, is Legge's lecture (line 4024); the card does not state it. The year 845 for Wu Tsung's edict is Legge's note (line 4358) and the "sixth year" line 4264; it is Widely Accepted and the card gives both.
- Identifying Olopun with the census's Alopen. Legge says Olopun "is a Syriac name" (line 1036); no held line says the stone's Olopun and the census's Alopen are one man. The card says "The tree's entry gives the name Alopen."
- "Michael wrote about five hundred years later." This is the card's own count from the years in the title of Chabot's edition (1166-1199, vol. 3 line 1) and the year 942 of the Greeks.
- Names. Mingana calls the catholicos of 1301 "Yahb Alaha V., the Turk" (line 3528); Budge, Sliba and the census call the patriarch of 1281 to 1317 Yahballaha III. The card says "Yahballaha, the Turk" for 1301 and "Yahballaha III" only in influential, from the census. Whether the two are the same man is the census's identification, not shown by a line here.
- "Counted from 312 BC" notes. Every year of the Greeks is turned into our counting by the rule above. The Chronicle of Edessa's translator does the same for 465 (line 49: "July 11th, 154 A.D."); the others are the card's own counting.
- Wigram's "melet". The word is his; the card glosses it as a community the state tolerates under its own head. No held line from the Persian period uses the word.

### 3. Modern views stated as fact, in the card's sources or the tree's own entries it draws on

Origin record, lane 1 (`RIVER_ORIGINS`, `cft-website/index.html` line 150511):
- "historians treat that story as legend": a modern view stated as fact. Held: Eusebius gives the letters as copied from Edessa's archives (I.13.5, lines 9498-9500, 9519-9524). The only held lines that call the letters forged are the translator's endnotes (lines 9507-9511). Labourt, in the held 1904 book, writes that the attribution to Thomas "est peut-être légendaire" (note, line 1656), the nearest historian's line, and it concerns Thomas, not the letters.
- "it is first seen around 200": no held line says Christians at Edessa are first seen then; the held lines show Bardesanes born about 154 (Chronicle line 49) and Tatian's break about 172 (Jerome's Chronicle line 43059). The flood line is about 201. 200 is the census's placing year.
- "grew from the first churches, not from the Greek-speaking family": no held line says this; it is also a "not X but Y" turn.
- The record's quote, lines 9483-9485, starts at "one of the twelve apostles": the name the reason gives, Thomas, is on line 9482. The reason says "the apostle Thomas sent Thaddeus, one of the Seventy": Eusebius's copied account has Judas who was also called Thomas send Thaddeus (lines 9594-9601), and the Doctrine of Addai has Judas Thomas send Addai, one of the seventy-two (line 29).

Census entry `syriac-edessa-nisibis`:
- `sources`, Aphrahat: "Twenty-three dated letters written from inside the Persian empire, 336-345". Held (Demonstration XXII.25, lines 28554-28561): "twenty-two discourses" in the 648th and 655th years of Alexander; the translator's note gives 337 and 344. No held line says 345 or twenty-three.
- `sources`, Chronicle of Edessa: "its year-201 flood entry is the earliest hard evidence of a Christian community at Edessa": a modern judgment. Chronicle line 53 gives the year 513 and "the temple of the church of the Christians"; no held line calls it the earliest evidence.
- `voices`, Jacob: "bishop of Nisibis from about 309 and a signatory at the Council of Nicaea in 325". No held line gives 309 or "signatory". The Chronicle gives his death only (line 77: "In the year 649, died Mar Jacob, bishop of Nisibis"); the translator's note, line 280, says "He was at the council of Nicea".
- `legacy`: "Tradition credits Bishop Rabbula of Edessa (411-435) with the change" from the Diatessaron to the Peshitta, "founded around 490" for the school at Nisibis, "by the seventh century as far as Tang-dynasty China". No line opened for this card holds the Rabbula claim or the year 490. The stele (Legge) holds the Tang mission, from the reign of T'ai Tsung.
- `experienceToday` (and `syriac-orthodox-under-islam` `legacy`): "Mor Gabriel Monastery ... founded in 397". No held line opened.

Other lane entries drawn on:
- `persian-church-of-the-east-early` `why`: "Under Shapur II, the catholicos Shemon bar Sabbae was executed in the 340s after refusing to collect a punitive tax on Christians". Sozomen II.9 (lines 28885-28899) says Shapur taxed the Christians heavily, entrusted the exaction to cruel men, ordered the priests killed, and arrested Symeon "as a traitor to the kingdom and the religion"; Symeon refuses to worship the sun (lines 28911-28917). No held line says he refused to collect a tax. The "340s" is the translator's "A.D. 343" (lines 28881-28882).
- `the-church-of-the-east-under-persia` `why`: "By the 550s a bishop appointed from Persia served at Kalyan". Cosmas (lines 7208-7211) says there is a bishop "who is appointed from Persia" at Calliana; the date "around 550" is modern. The census edge (Inferential-Thin) already says Cosmas does not date the pepper-coast church or tie it to Kerala.
- `the-church-of-the-east-under-persia` `legacy` and `persian-church-of-the-east-early` `legacy`: "the most widely spread Christian body in the world"; "the widest geographical reach of any Christian body on earth". A modern judgment; no held line.
- `syriac-orthodox-west-syriac-christianity` `why`: "Under Justinian, this church had no legal right to exist. Jacob Baradaeus was made its bishop when the Ghassanid Arab king Harith asked, and the empress Theodora backed it ... When Byzantine power fell at Yarmouk in 636". John of Ephesus line 26280-26282 holds only that James received the high priesthood of Edessa and Theodore that of Hirtha of the Saracens; Michael line 32415 has "En l'an 5 de 'Omar" for Yarmuk, not 636. The rest was not opened.
- `syriac-renaissance` `why` and `legacy`: "the Syriac Orthodox Church produced its best writing in four hundred years"; "Scholars see this period as the last great flowering of Syriac writing before a long decline". A modern view stated as fact. Also "Michael the Syrian ... compiled a world chronicle" ("world" is the census's word; the card says chronicle).
- `church-of-the-east-under-the-mongols` `why` and `legacy`: "his teacher Rabban Bar Sauma"; "Ghazan ... had turned to Islam in 1295"; "A church that once ran from Cyprus to China". No held line opened for the teacher, 1295 or the reach.
- `st-thomas-christians-of-india` `why`: "a set of copper plates from around 849 recording a local ruler's grant of land and standing to the church at Kollam" and "granite crosses carved with Persian inscriptions". No text on these was opened; the edge note says "Mingana read the bishop's name on the Kollam copper plates as Sabrisho", and the Mingana file was read only at the lines cited.
- `the-sayfo-and-the-syriac-diaspora` `why` and `legacy`: "what survivors called the Sayfo, the sword" and "By then the Sayfo had its standard scholarly study, David Gaunt's of 2006". Naayem (1921, held) does not use the word Sayfo (searched). Gaunt and the other studies were not opened.
- `the-malankara-churches-orthodox-and-jacobite` `why`: the 1912, 1958, 1975 and 1995 events rest on the churches' own histories and court records; no held text covers them (the edge cites the Malankara Orthodox site, not held).
- `maronite-christianity` `why`: "William of Tyre describes the union around 1182" and "in 1215 the patriarch Jeremiah al-Amshitti traveled to Rome". The census edges mark both Dominant Modern Reconstruction, resting on modern historians of the Maronites; none is used in the card.

Historians' own positions (no historian is called neutral):
- Wigram was head of the Archbishop of Canterbury's mission to the Assyrians. His 1910 book ends its doctrinal chapters by asking whether the church "that uses them" is "guilty of what we call Nestorianism" (lines 14740-14743), and he writes that the dispute was "a misunderstanding" that the right men could have settled (lines 15334-15338). The card uses neither judgment.
- Badger was an English clergyman at Mosul who disliked Rome's work among these churches (census `church-of-the-east-three-patriarchates` `sourcing`). Labourt wrote as a Catholic scholar (the same entry); the card gives Badger's 1681 and recognition lines as his account.
- Assemani wrote at Rome in 1725 and 1728 and calls Sulaka's side "catholics".
- Legge's 1888 lecture says "Nestorianism never recovered from the disaster of 845" (line 4393). The card does not use it.
- Where two historians differ the card says so: Wigram and Labourt on how early the church reached Persia (period 2); Wigram 489 and the Chronicle of Edessa year 800 on the closing of the school at Edessa.

### 4. Other things for Mark

- The river card page needs ids that no census movement carries (`aphrahat`, `michael-the-syrian`, `bar-hebraeus`, `yahballaha-iii`, `aleixo-de-menezes`, `yohannan-hormizd`, `mar-shimun-xxi`). They are written as ids the page can show as plain names.
- The card is long: 20 periods, 107 lines. It follows the whole river to today as the spec asks. A shorter card would drop the periods marked "date unknown" in the first two and the Malabar period's separate lines.
- The tree has no entry for the Syriac Orthodox church between 1300 and 1915, nor for the Syro-Malabar Catholic Church, whose line the Malankara entries say they leave out (census `st-thomas-christians-under-portuguese-pressure-d` `livingEvidence`).
- Era 1's record on this river is thin between about 201 and 312, as the earlier draft said; the card now says it in `uncertain`.

## Not found

- Saeki 1916, Wright 1894, Rae 1892 and Burkitt 1904 are not in `cic/texts/` (searched by file name and by the corpus map `cic/texts/REGISTRY.yaml` for their titles and authors). They are listed in `modernWorks` only.
- Duval's La littérature syriaque, Fortescue, Yule and Cordier's Cathay and the Way Thither volume 1, Stewart 1928 and Moule 1930: not held or not opened (only Cathay vol. 3, Marco Polo and Marignolli are held; not used).
- A held text for the Kollam copper plates, for Aphrahat's date beyond Demonstration XXII, for the Chronicle of Seert or Thomas of Marga on this river's periods (held but not used: the Chronicle of Seert and Thomas of Marga were not read for this card), and for any history by a member of the Church of the East written before 1931.
- Gaunt's study of the Sayfo, Let Them Not Return, and every book on 1915 to 2010 beyond Wigram 1929 and Naayem 1921: not held. The card has no lines after 1915; the tree's entries alone carry the river from 1915 to today.
- A held line for the years 1653 and 1886 (see Flags, section 2). The years 1516 and 1778 are held (Mansi 32, lines 63557-63558; Badger, lines 8048-8059).

## Re-read for the four faults

- A claim told as fact where the old sources differ: the founding story is Eusebius's and the Doctrine's own telling, each marked a report or a later work; the healing is in the account's voice; Eusebius's 340 and the Doctrine's 343 are both given. Tatian's motive is Irenaeus's judgment, marked as his opponent's. Sozomen's and the acts' reasons for the king's turn are both given. The wonders (Sozomen's gnats at Nisibis, Maruthas's miracles) are left out. Wigram and Labourt are set side by side, not blended. Each historian line begins with the historian's name and is marked Dominant Modern Reconstruction.
- A modern view told as the record: none stated as fact in a timeline line; each modern reading carries the historian's name. Legge's judgments and Wigram's doctrinal claims are left out.
- A date or detail moved onto the wrong event: dates come from each source's own year or month and are counted by the rule above. The year 410 comes from the synod's own eleventh year of Yazdegerd and from Wigram's line 4810 (Epiphany, 410); 424 from Wigram line 6139 only. Years of the Arabs are given as the editors give them.
- The record's force or conflict softened: the flood's two thousand dead are told; the king's tax and the killing of priests are told; Diamper's order to destroy the Syriac books is told; the Jesuits' oppression is told as the people's own charge ("They write that"). Naayem's two million is told as his count.
- Style: American spelling; no "world" in visitor-facing text except the Labourt title (fixed: "church of the Roman Empire"); the words legacy, profound, testament, tapestry, enduring and remarkable do not appear in card text (the book title "Old and New Testament" is a quotation inside the Doctrine's own phrase); no dash for drama; each church word is glossed where first met (catholicos, patriarch, metropolitan, melet, Monophysite, pallium, Chalcedon, Diatessaron, Nestorian). Sentences run long in some historian lines because they carry the historian's name; none is cut.
