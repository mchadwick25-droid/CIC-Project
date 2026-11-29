# River card draft: Greek East (lane 3), on the whole-river template

Writer: card writer (Sonnet), 2026-11-29. Draft only; not checked, not committed. Card file: `river-greek-east.new.layout.json` in this folder. The independent checker should read every line below against its file and lines.

Every quoted fragment named below was machine-checked to occur inside the stated file lines (tags and translators' notes removed, hyphenated line ends joined, whitespace collapsed, curly and straight quotes treated alike). That check tests words, not authorship or sense: the checker should read each passage. For Stanley and Fortescue the scan text is the archive.org djvu text, downloaded into `/tmp/ge/arch/` (not the repository); lines given are that file's.

## 1. What was built

- **Timeline:** 10 periods, 47 lines. Old-source lines (Documented or Widely Accepted for a translator's year): 37. Lines resting on a modern historian, all marked Dominant Modern Reconstruction: 10 (Hefele 2, Mouravieff 5, Stanley 1, Fortescue 2). Every line carries a `confidence`, including Documented.
- **Most influential:** 18 traditions and 8 people. Option A: each rests on a held line, on census edges read in `cic-website/data/world-census.json` (type and confidence copied by script from the edges), or both. No entry rests on witness status alone.
- **Schema:** exactly the Africa file's keys and order: `id, lane, title, dates, datesNote, shortDescription, timeline, influential, legacy, uncertain, briefSources, modernWorks`. Period: `when, headline, witness?, lines`. Line: `when, text, reference, note?, confidence`. `lane` is 3 and `title` "Greek East", as the page's `FAM` record names the river. Nothing is hand-written for the direct line, origin record or crossing links.
- **Reading level** (`engine.m1.profile_readability.grade_profile_text`, whole running text of the card, 4,492 words): grade 9.2, names out 7.2, reading ease (names out) 69.6, 14.6 words a sentence, 20% short sentences, longest sentence 44 words (a list item in `uncertain`). Both hard limits hold (names-out grade under 10, ease over 60).

## 2. Lessons applied (from the Africa and Early Church checks)

- Each historian line names the historian and the work, and says whose account it is. Historians used: Hefele, Mouravieff, Stanley, Fortescue, Platon (all on the approved list). A primary source is not called a historian.
- Every modern line was read in the text I opened. Hefele is read in the held Clark volume 5, except the opening of the council of 553, which is read as printed in the Nicene and Post-Nicene Fathers (it gives his volume 4, p. 289; I did not open his volume 4 for it, and the line says so).
- No translator's heading, note or running head is given as the ancient writer. Each such year says in the line's `note` whose it is.
- No claim is repeated across timeline lines. The influential entries re-state a line only to give its reason.
- No date the sources do not fix without its working: 398 (translator's notes in Socrates), 189 (Commodus count), 1347 (Bonn margin), 1655 (Mouravieff's margin).
- "The tree", never "the census", in visible text. `Census` appears only inside `reference` as a source name. No "world".

## 3. Timeline: every line, its source and its date

File short forms: E = `npnf201_eusebius-church-history-life-of-constantine.xml`; N14 = `npnf214_seven-ecumenical-councils.xml`; S2 = `npnf202_socrates-sozomen-ecclesiastical-histories.xml`; the others are written out. Quote fragments are copied from the file (OCR errors and translators' spellings kept).

### Period 1: From the Jews' last siege under Hadrian to the reign of Aurelian / Jerusalem's bishops, a Palestinian council on Easter, and the council at Antioch

Witness at the head: Eusebius of Caesarea, Church History.

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | after the last siege of the Jews, under Hadrian | Eusebius lists fifteen bishops of Jerusalem, from James, called the brother of the Lord, to Judas. He says ... | npnf201_eusebius-church-history-life-of- | 21227-21263 | "The first, then, was James, the so-called brother of the Lord" ... "and finally, the fifteenth, Judas" ... "all of them belonging to the circumcision" ... "the bishops of the circumcision ceased at this time" | Documented |
| 2 | date unknown | Eusebius writes that Narcissus was the fifteenth bishop of Jerusalem since the siege of the Jews under Hadr... | npnf201_eusebius-church-history-life-of- | 28795-28836; 28877-28888 | "He was the fifteenth in succession from the siege of the Jews under Adrian" ... "from that time first the church in Jerusalem was composed of Gentiles" ... "Marcus was the first Gentile bishop that presided over them" ... "Narcissus, the thirtieth in regular succession from the apostles" | Documented |
| 3 | in the tenth year of Commodus, about 189 | Eusebius names the heads of three great churches in that year. Serapion is bishop of Antioch, Theophilus pr... | npnf201_eusebius-church-history-life-of- | 31002-31076 | "tenth year of the reign of Commodus" ... "Serapion, the eighth from the apostles, was still well known as bishop of the church at Antioch" ... "Theophilus presided at Cæsarea in Palestine" ... "still had charge of the church at Jerusalem" | Widely Accepted |
| 4 | date unknown | Eusebius says a writing is still extant from the bishops who met in Palestine, led by Theophilus of Caesare... | npnf201_eusebius-church-history-life-of- | 31262-31271 | "the mystery of the resurrection of the Lord should be celebrated on no other but the Lord’s day" ... "still extant a writing of those who were then assembled in Palestine" ... "Theophilus, bishop of Cæsarea, and Narcissus, bishop of Jerusalem, presided" | Documented |
| 5 | date unknown | Eusebius writes that many pupils came to Origen at Caesarea. He names Theodorus, later known as Gregory, an... | npnf201_eusebius-church-history-life-of- | 36568-36571; 36676-36678 | "many pupils came to him not only from the vicinity, but also from other countries" ... "Among these Theodorus, the same that was distinguished among the bishops of our day under the name of Gregory" ... "and his brother Athenodorus" ... "we know to have been especially celebrated" | Documented |
| 6 | in the time of Gallienus | At Antioch, Eusebius writes, Paul of Samosata held that Christ was by nature a common man. Pastors from eve... | npnf201_eusebius-church-history-life-of- | 41838-41861; 41870-41892; 41901-41906 | "low and degraded views of Christ, namely, that in his nature he was a common man" ... "made haste to assemble at Antioch" ... "Firmilianus, bishop of Cæsarea in Cappadocia" ... "the brothers Gregory and Athenodorus, pastors of the churches in Pontus" ... "Dionysius died in the twelfth year of the reign of Gallienus" | Documented |
| 7 | in the reign of Aurelian | Eusebius writes that a final synod of many bishops excommunicated Paul. He says Malchion, a presbyter and h... | npnf201_eusebius-church-history-life-of- | 41915-41930; 41936-41984 | "delivered the government to Aurelian" ... "a final synod composed of a great many bishops was held" ... "excommunicated from the Catholic Church under heaven" ... "Malchion especially drew him out of his hiding-place and refuted him" ... "principal of the sophist school of Grecian learning in Antioch" ... "taken down by stenographers" | Documented |

- Line 1 note: Eusebius gives the list where he says the bishops of the circumcision ceased. He gives no years for them.
- Line 3 note: Commodus's first year is about 180, so his tenth is about 189. The translator's note on this line gives 189.
- Line 4 note: Eusebius names writings on the same question from Rome under Bishop Victor's name, from Pontus, Gaul and Corinth.
- Line 6 note: Eusebius ties the meetings to the reign of Gallienus by the death of Dionysius of Alexandria during them.
- Line 7 note: Eusebius says the record of the debate was still extant in his day.

### Period 2: From Nicaea in 325 to Constantinople in 381 / Nicaea's creed, a place of honor for Jerusalem, Macrina and Basil, and New Rome

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | 325 | The Council of Nicaea sets out its creed. The Son is "of the substance of the Father", "being of one substa... | npnf214_seven-ecumenical-councils.xml | 2285; 2408-2429 | "a.d. 325" ... "of the substance of the Father" ... "being of one substance" ... "there was a time when the Son of God was not" ... "the Catholic and Apostolic Church anathematizes them" | Widely Accepted |
| 2 | 325 | Canon 7 says that custom and ancient tradition have prevailed that the bishop of Aelia, that is Jerusalem, ... | npnf214_seven-ecumenical-councils.xml | 3600-3604 | "the Bishop of Ælia [i.e., Jerusalem] should be honoured" ... "saving its due dignity to the Metropolis, have the next place of honour" | Widely Accepted |
| 3 | date unknown | Gregory of Nyssa writes that his sister Macrina took their brother Basil in hand. She drew him from the pri... | gregory-nyssa_life-of-macrina_clarke1916 | 136 | "Macrina took him in hand" ... "draw him also toward the mark of philosophy" ... "puffed up beyond measure with the pride of oratory" ... "His renunciation of property was complete" | Documented |
| 4 | 381 | At Constantinople, canon 3 gives the bishop of Constantinople the prerogative of honor after the bishop of ... | npnf214_seven-ecumenical-councils.xml | 13208; 14396-14400 | "a.d. 381" ... "The Bishop of Constantinople, however, shall have the prerogative of honour after the Bishop of Rome" ... "because Constantinople is New Rome" | Widely Accepted |

- Line 1 note: The year 325 is the translator's heading.
- Line 2 note: The year 325 is the translator's heading.
- Line 3 note: The file is W. K. Lowther Clarke's English of 1916.
- Line 4 note: The year 381 is the translator's heading.

### Period 3: From John's ordination, about 398, to Chalcedon in 451 / John deposed, a quarrel over Mary's title, two natures defined, and New Rome's rank

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | 26 February, about 398 | Socrates writes that after Nectarius died, the church of Constantinople sent for John, a presbyter of Antio... | npnf202_socrates-sozomen-ecclesiastical- | 17038-17114 | "it was determined to send for John" ... "a presbyter of the church at Antioch" ... "John was invested with the episcopal dignity on the 26th of February" | Widely Accepted |
| 2 | date unknown | Socrates writes that the bishops met at the Oak, near Chalcedon, and cited John four times. He refused to m... | npnf202_socrates-sozomen-ecclesiastical- | 18260-18307 | "Theophilus had so openly avowed his hostility to John" ... "convened in one of the suburbs of Chalcedon" ... "repeated their citation four times in succession" ... "refusal to meet them as his judges" ... "deposed him without assigning any other cause for his deposition but that he refused to obey the summons" ... "commanded that he should be immediately expelled, and sent into exile" | Documented |
| 3 | date unknown | Socrates writes that Anastasius, a presbyter Nestorius brought from Antioch, preached, "Let no one call Mar... | npnf202_socrates-sozomen-ecclesiastical-; npnf214_seven-ecumenical-councils.xml | 20697-20747; 16299-16304 | "a presbyter named Anastasius" ... "Let no one call Mary Theotocos" ... "totally rejected the epithet Theotocos" ... "divided the church" ... "the Holy Virgin is the Mother of God" | Documented |
| 4 | date unknown | Socrates gives his own judgment. Having read Nestorius's writings, he finds him an unlearned man. He cannot... | npnf202_socrates-sozomen-ecclesiastical- | 20748-20756 | "I have found him an unlearned man" ... "I cannot then concede that he was either a follower of Paul of Samosata or of Photinus, or that he denied the Divinity of Christ" ... "he seemed scared at the term Theotocos" | Documented |
| 5 | date unknown | Cyril of Alexandria's first anathematism says that anyone who will not confess the Emmanuel to be very God,... | npnf214_seven-ecumenical-councils.xml | 16294-16318 | "If anyone will not confess that the Emmanuel is very God, and that therefore the Holy Virgin is the Mother of God" ... "let him be anathema" ... "If anyone says that the Emmanuel is true God, and not rather God with us" | Documented |
| 6 | 451 | At Chalcedon the council teaches one Christ, "perfect in Godhead and perfect in manhood", "consubstantial w... | npnf214_seven-ecumenical-councils.xml | 18942; 20278-20298 | "a.d. 451" ... "perfect in Godhead and perfect in manhood" ... "consubstantial with the Father as touching his Godhead" ... "consubstantial with us as touching his manhood" ... "to be in two natures, unconfusedly, immutably, indivisibly, inseparably" | Widely Accepted |
| 7 | 451 | Canon 28 says the Fathers gave privileges to the throne of old Rome "because it was the royal city". The co... | npnf214_seven-ecumenical-councils.xml | 22216-22242 | "because it was the royal city" ... "gave equal privileges" ... "rank next after her" ... "should be ordained by the archbishop of Constantinople" ... "in the Pontic, the Asian, and the Thracian dioceses" | Widely Accepted |

- Line 1 note: Socrates names consulates, not years. The translator's notes give 397 for the one in which Nectarius died and 398 for the next, in which John was ordained.
- Line 2 note: Socrates says Theophilus of Alexandria had shown open hostility to John.
- Line 3 note: Theotocos is the title Mother of God (council text, lines 16299-16301).
- Line 4 note: This is Socrates's judgment, kept in his voice.
- Line 5 note: The translator prints Nestorius's answers from Migne's edition of Marius Mercator.
- Line 6 note: The year 451 is the translator's heading.
- Line 7 note: The year 451 is the translator's heading for the council.

### Period 4: From Zeno's Henoticon, 482, to the council of 553 / A formula for unity, Hagia Sophia restored, and a council against defenders of Theodore and Ibas

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | 482 | Evagrius copies the Henoticon of the emperor Zeno, written to Alexandria, Egypt, Libya and Pentapolis. Zeno... | evagrius-scholasticus_ecclesiastical-his | 589-590; 5875; 5922-5934; 5953-5958; 5990-5996; 6026-6030 | "Chap. XIII. Publication of the Henoticon of Zeno" ... "Chap. XIV. The Henoticon (Instrument of Union)" ... "HENOTICON OF ZENO.—A.D. 482" ... "throughout Alexandria, Egypt, Libya, and Pentapolis" ... "imploring us with tears that unity should be procured for the churches" ... "Nestorius we also anathematise, together with" ... "whether at Chalcedon or in any synod whatever, we anathematise" | Widely Accepted |
| 2 | date unknown | Procopius writes that in the rebellion called Nika the people burned the church that the people of Byzantiu... | procopius_buildings_stewart1888.txt | 398-424 | "assailed the Emperor Justinian in the rebellion called Nika" ... "ventured to burn the church of the Christians" ... "the people of Byzantium call Sophia" ... "Anthemius of Tralles" ... "Isidorus, a Milesian by birth" | Documented |
| 3 | 5 May 553 | Hefele, in History of the Councils, vol. 4, writes that the synod opened on 5 May 553 at Constantinople by ... | npnf214_seven-ecumenical-councils.xml | 22874-22883 | "In accordance with the imperial command, but without the assent of the Pope, the synod was opened on the 5th of May a.d. 553" ... "Eutychius of Constantinople, who presided, Apollinaris of Alexandria, Domninus of Antioch" ... "145 other metropolitans and bishops" | Dominant Modern Reconstruction |
| 4 | 553 | The council's twelfth capitulum anathematizes anyone who defends Theodore of Mopsuestia. Its fourteenth doe... | npnf214_seven-ecumenical-councils.xml | 22849; 23902-23979 | "a.d. 553" ... "If anyone defends the impious Theodore of Mopsuestia" ... "If anyone shall defend that letter which Ibas is said to have written to Maris the Persian" ... "in which letter also he reprehends St. Cyril as a heretic" ... "let him be anathema" | Widely Accepted |

- Line 1 note: The year 482 is the translator's running head. The edition's table of contents puts these chapters in Book III.
- Line 2 note: Procopius wrote the Buildings in praise of Justinian's works.
- Line 3 note: Hefele's passage is read in the English printed in the Nicene and Post-Nicene Fathers, which gives his volume and page. His own volume 4 was not opened for this line.
- Line 4 note: The year 553 is the translator's heading.

### Period 5: From 655 to 787 / Maximus tried, two wills defined, and images attacked and defended

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | in the summer of 655, in Hefele's account | Hefele, in History of the Councils, vol. 5, writes that Maximus was examined at Constantinople in the summe... | hefele_history-of-the-councils-v5-626-78 | 5004; 5045-5047; 6683-6685; 6712-6718 | "the unhappy Typus, A.D. 648" ... "no longer have permission in any way to contend and to quarrel with one another over one will and one energy, or two energies and two wills" ... "in the summer of the year 655, after the death of Pyrrhus" ... "only one was well founded, that he had anathematised the Typus" ... "not on the Emperor" ... "only on a document which did not proceed from him" | Dominant Modern Reconstruction |
| 2 | 680 to 681 | The Sixth Council meets in Constantinople, in the hall of the imperial palace called Trullus. It declares t... | npnf214_seven-ecumenical-councils.xml | 24540; 25764-25768; 25862-25868 | "a.d. 680–681" ... "in this God-protected and royal city of Constantinople, New Rome, in the Hall of the imperial Palace, called Trullus" ... "are two natural wills and two natural operations" ... "his human will follows and that not as resisting and reluctant, but rather as subject to his divine and omnipotent will" | Widely Accepted |
| 3 | date unknown | John of Damascus writes that some find fault with Christians for honoring the image of the Savior and of th... | npnf209_hilary-poitiers-john-damascus.xm | 36226-36240 | "find fault with us for worshipping and honouring the image of our Saviour" ... "in the beginning God created man after His own image" ... "the honour given to the image passes over to the prototype" | Documented |
| 4 | 754 | The acts of 787 preserve the definition of an iconoclast council of 754. It says "the unlawful art of paint... | npnf214_seven-ecumenical-councils.xml | 39196-39208; 39250-39253; 39268-39272 | "the one reading the heretical statement and the other the orthodox answer" ... "A.D. 754" ... "the unlawful art of painting living creatures blasphemed the fundamental doctrine of our salvation" ... "He makes an image and calls it Christ" ... "depicted the Godhead which cannot be represented" | Widely Accepted |
| 5 | 787 | The Second Council of Nicaea defines that "the venerable and holy images" are to be set forth in churches. ... | npnf214_seven-ecumenical-councils.xml | 37859; 39729-39753 | "a.d. 787" ... "the venerable and holy images" ... "due salutation and honourable reverence" ... "the honour which is paid to the image passes on to that which the image represents" | Widely Accepted |

- Line 1 note: Hefele writes as a Catholic bishop of the nineteenth century, summarizing the acts of Maximus's trial.
- Line 2 note: The years are the translator's heading.
- Line 3 note: The file is the English of the Nicene and Post-Nicene Fathers.
- Line 4 note: The year 754 is the translator's heading. We have this text because the acts of 787 read it aloud, and then read the answer to it.
- Line 5 note: The year 787 is the translator's heading.

### Period 6: From the middle of the ninth century to 1054 / Slavonic translators, Vladimir's baptism, and the legates' bull

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | about the middle of the ninth century, in Mouravieff's phrase | Mouravieff, in History of the Church of Russia, writes that the Bulgarians, the Moravians and the Slavonian... | mouravieff_history-of-the-church-of-russ | 890-904 | "Baptism about the middle of the ninth century" ... "reign of the Greek Emperor Michael, and the Patriarchate of the illustrious Photius" ... "two learned Greek brothers, translated into the Slavonic the New Testament and the books used in Divine service" | Dominant Modern Reconstruction |
| 2 | 6496 (988) | The Russian Primary Chronicle says that in 6496 (988) Vladimir marched against Kherson, a Greek city. It sa... | russian-primary-chronicle_cross1930.txt | 10353-10389 | "in 6496 (988), Vladimir marched with an armed force against Kherson, a Greek city" ... "he would be baptized" ... "If you are baptized, you shall have her to wife" | Widely Accepted |
| 3 | 6496 (988) | The Chronicle says the bishop of Kherson baptized Vladimir, who at once received his sight. It says the pri... | russian-primary-chronicle_cross1930.txt | 10412-10431; 10496-10514 | "The Bishop of Kherson, together with the Princess’s priests" ... "baptized Vladimir" ... "he straightway received his sight" ... "Believe also, they said, in the seven councils of the Church" ... "and cursed those who do not worship images" | Documented |
| 4 | 1054 | The legates of the pope, Cardinal Humbert, Archbishop Peter of Amalfi and the chancellor Frederick, sign a ... | mirbt_quellen-zur-geschichte-des-papsttu | 9938-9990 | "Exkommunikation gegen d. Patriarchen Michael Caerularius" ... "(1054)" ... "cardinalis episcopus sanctae Romanae ecclesiae; Petrus, Amalfitanorum archiepiscopus" ... "Fridericus, diaconus et" ... "abusive dictum patriarcham" ... "absciderunt a symbolo" ... "sint anathema Maranatha" | Documented |

- Line 1 note: Mouravieff was an official of the Russian Holy Synod writing in 1838. This is an Orthodox account, centered on Russia.
- Line 2 note: The 988 in brackets is the translator Cross's. The Chronicle's own year, 6496, counts from the creation of the world.
- Line 3 note: The cure of his eyes stays in the Chronicle's voice.
- Line 4 note: This is the legates' own charge, in Latin. The card holds no Greek text of the answer. The year 1054 is in Mirbt's heading.

### Period 7: From 1347 to 1453 / Palamas's teaching affirmed, and Constantinople under the sultan

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | 1347, by the Bonn edition's margin | The emperor John Cantacuzenus writes in his History that the bishops drew up a tome on the faith. In it the... | cantacuzenus_historiarum-libri-iv-v3-grc | 1411-1419; 1326; 1438 | "de dogmatis tomum edunt" ... "Acindynum eiusque coetum" ... "prave atque impie de religione sentire" ... "Palamam autem cum sui similibus divinorum" ... "consentanea et sapere et profiteri" ... "Tali modo Ioannes patriarcha throno eiectus est" ... "A. C. 1347" ... "A. C. 1347" | Widely Accepted |
| 2 | 29 May 1453 | Fortescue, in The Orthodox Eastern Church, writes that after the Turks took the city on 29 May 1453, Mehmed... | orthodoxeasternc00fortuoft.txt | 11680-11716 | "massacre of May 29th" ... "he made the metropolitans choose George Scholarios" ... "Scholarios became Gennadios II (1453-1456)" ... "gave him a diploma (berat) exactly defining his rights" ... "have received, each one as soon as he is elected, the berat" | Dominant Modern Reconstruction |

- Line 1 note: Cantacuzenus writes of his own reign. The year is the margin of the Bonn edition, which reads 1347 on the pages either side of this passage. The Latin is the edition's parallel version.
- Line 2 note: Fortescue was a Catholic priest, and he writes sharply of this arrangement. This is a Catholic outsider's account.

### Period 8: From 1589 to 1672 / A patriarch for Moscow, Nikon's corrected books, Avvakum's answer, and a synod at Jerusalem

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | 19 January 1589, in Mouravieff's account | Mouravieff writes that Jeremiah II, patriarch of Constantinople, came to Moscow to ask the tsar for help, d... | mouravieff_history-of-the-church-of-russ | 6001-6006; 13501-13524 | "Deprived by the Turks of his ancient patriarchal Church, Jeremiah came to beg assistance from the Tsar Theodore" ... "On the nineteenth day of January, 1589, there met in the royal city of Moscow a great spiritual synod of the whole kingdom of Russia" ... "the consent of the Most Holy Jeremiah to appoint a patriarch for the kingdom of Moscow" | Dominant Modern Reconstruction |
| 2 | 1655, by the margin of Mouravieff's page | Mouravieff writes that Nikon, soon after becoming patriarch, found that the printed Moscow books differed f... | mouravieff_history-of-the-church-of-russ | 9248-9310 | "he was shocked to discover that there were discrepancies between them and the earliest copies" ... "1655." ... "entreated the Tsar to convoke a council in his palace" ... "It is meet and right to correct the new books by the old Slavonic and Greek manuscripts" | Dominant Modern Reconstruction |
| 3 | date unknown | Mouravieff adds that Nikon asked the visiting patriarchs Macarius of Antioch and Gabriel of Serbia how the ... | mouravieff_history-of-the-church-of-russ | 9360-9381 | "Patriarchs Macarius of Antioch and Gabriel of Servia" ... "Nikon particularly enquired of them respecting the position of the fingers in making the sign of the Cross in the East" ... "the Orthodox Greek Church from the very beginning down to the present time has always joined together and still joins together to make the sign of the Cross the three first large fingers" | Dominant Modern Reconstruction |
| 4 | date unknown, in Lent after Nikon became patriarch | Avvakum writes in his own Life that Nikon sent a letter in Lent. It said, "According to the tradition of th... | avvakum_life-of-archpriest-avvakum_harri | 2102-2132 | "According to the tradition of the holy Apostles and the Fathers, it is not seemly to make obeisance in church to the knee, it should be no lower than the girdle, and moreover it behoves you to sign yourselves with three fingers" ... "It was as if Winter was of a mind to come; our hearts froze" | Documented |
| 5 | 1672, the year on the edition's title | The Synod of Jerusalem under Dositheus, patriarch of Jerusalem, meets in 1672. In its third decree it says ... | dositheus_acts-and-decrees-synod-jerusal | 140; 4404-4419 | "DOSITHEUS, PATRIARCH OF JERUSALEM IN 1672" ... "We believe the most good God to have from eternity predestinated unto glory those whom He hath chosen" ... "since He foreknew the one would make a right use of their free-will" | Widely Accepted |

- Line 1 note: Mouravieff was an official of the Russian Holy Synod. This is an Orthodox account, centered on Russia.
- Line 2 note: The year is the figure printed in the margin of Mouravieff's page.
- Line 3 note: Mouravieff was an official of the Russian Holy Synod. This is an Orthodox account, centered on Russia.
- Line 4 note: Avvakum opposed Nikon's changes. This is his own account, in the English of Harrison and Mirrlees (1924).
- Line 5 note: The year is on the title of Robertson's 1899 English edition. Robertson writes in his introduction that the synod met to condemn a confession published under Cyril Lucar's name.

### Period 9: From 1721 to 1850 / The Holy Synod, a Russian bishop's teaching, a Greek national church, and a Synod-approved catechism

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | 1721, in Mouravieff's account | Mouravieff writes that a council at the start of 1721 read and signed a Spiritual Regulation for governing ... | mouravieff_history-of-the-church-of-russ | 12646-12706 | "a council convoked in the new capital at the commencement of the year 1721" ... "AND now was solemnly opened in the presence of the" ... "Emperor Peter this standing spiritual synod" ... "and prayers where the patriarchs were formerly mentioned" ... "was honoured with the title of President of the Most Holy Synod" | Dominant Modern Reconstruction |
| 2 | in Peter the Great's reign | Stanley, in Lectures on the History of the Eastern Church, lecture 12, says the main constitutional change ... | lectureseasternc00stanuoft.txt | 22655-22700 | "the substitution of a Synod consisting of prelates, presided over by the Emperor or his secretary" ... "was hardly altered by the change" | Dominant Modern Reconstruction |
| 3 | 1765, in the translator's memoir | Platon, later metropolitan of Moscow, wrote a Summary of Christian Divinity. He says the Holy Spirit procee... | platon_present-state-of-the-greek-church | 146-149; 5758-5782 | "was written by Platon, late Metropolitan of Moscow" ... "in 1765" ... "proceeding from the Father alone" ... "daringly added, without any foundation, and in opposition to all antiquity, and from the Son" ... "proceeds from the Father alone, and not from the Son also" | Widely Accepted |
| 4 | 1833, and 1850 for the Tomos | Fortescue writes that in July 1833 the Greek Parliament at Nauplion declared the national church autocephal... | orthodoxeasternc00fortuoft.txt | 14801-14860 | "In July, 1833, the Greek Parliament at Nauplion formally declared the National Church autocephalous, and set up a Holy Directing Synod to govern it" ... "So in 1850 Anthimos held a synod which published the famous Tomos" ... "The Tomos did recognize the Greek Church as autocephalous" | Dominant Modern Reconstruction |
| 5 | 1839, the year in the catechism's title | The Longer Catechism of the Russian church, prepared by Philaret and approved by the Most Holy Synod in 183... | schaff_creeds-of-christendom-v2-greek-la | 23894-23896; 39043-39047; 39308-39310 | "PREPARED BY PHILARET. REVISED AND APPROVED BY THE MOST HOLY SYNOD, A.D. 1839" ... "How many oecumenical Councils have there been" ... "Seven" ... "the Holy Ghost from all eternity proceeds from the Father" | Documented |

- Line 1 note: Mouravieff was an official of the Russian Holy Synod, so this is an account from inside it.
- Line 2 note: Stanley was an Anglican dean. This is his reading, and he sets it against Western ideas of church and state.
- Line 3 note: The year 1765 is the translator Pinkerton's, in his memoir. The teaching is Platon's own, written against the Roman addition.
- Line 4 note: Fortescue was a Catholic priest, and he writes sharply of the quarrel between Athens and the patriarchate. This is a Catholic outsider's account. Autocephalous means governing itself, with its own head.
- Line 5 note: The English is the translation of R. W. Blackmore, printed by Schaff.

### Period 10: From January 1918 to 1925 / Church and state separated in Russia, and the Orthodox at Stockholm

| # | Date shown | Card text (short) | File | Lines | Fragments the line rests on | Level |
|---|---|---|---|---|---|---|
| 1 | 23 January 1918, in Emhardt's account | Emhardt, in Religion in Soviet Russia, prints a decree of the Soviet government that he dates 23 January 19... | emhardt_religion-in-soviet-russia-anarch | 1530-1532; 1557; 1609-1610 | "Finally on January 23, 1918" ... "The Church is separated from the State" ... "No ecclesiastical or religious association has the right to possess property" | Widely Accepted |
| 2 | during the Christmas recess of the church council | Emhardt prints Tikhon's reply, issued in the patriarch's own name during the Christmas recess of the Sobor,... | emhardt_religion-in-soviet-russia-anarch | 1624-1665 | "the Patriarch, in his own name, during the Christmas recess of the Sobor, issued the following" ... "The humble Tikhon, by God’s grace Patriarch of Moscow and of all Russia" ... "it is in truth a satanic act" ... "we forbid you to present yourselves for the sacraments of Christ, and anathematize you" | Documented |
| 3 | 19 to 30 August 1925 | The official report of the Stockholm conference on Life and Work lists an Orthodox section. It names Photio... | life-and-work_stockholm-conference-1925- | 1-5; 2838-2850 | "held in Stockholm, 19-30 August, 1925" ... "THE ORTHODOX SECTION" ... "The Patriarch and Pope of Alexandria, Photios" ... "The Metropolitan of Thyateira, Germanos (representing the Patriarchate of Constantinople and the Church of Cyprus)" ... "Church of Bulgaria" ... "Church of Greece" | Documented |
| 4 | January 1920, as Germanos gives it | In the report, Germanos says the Ecumenical Patriarchate issued an Encyclical to all the Churches of Christ... | life-and-work_stockholm-conference-1925- | 28617-28636 | "As far back as January of that year the Ecumenical Patriarchate" ... "issued its well-known Encyclical to all the Churches of Christ, calling for an understanding and co-operation among the various churches on questions of practical importance" ... "meeting of your Conference at Geneva in August" | Widely Accepted |

- Line 1 note: Emhardt, an American author of 1929, is not one of the card's approved historians. The card takes only the decree's text and its date from him.
- Line 2 note: Tikhon's words are in the English of Emhardt's book. Emhardt gives no date on these lines. The words are Tikhon's own, in a document issued in his name.
- Line 3 note: The dates are in the title the Library file gives for the report.
- Line 4 note: Germanos says January of the year of the Geneva meeting. The scan prints that year as Ig20, which is read as 1920.

## 4. Most influential: each entry and what it rests on

| Entry | Years shown | Rests on | Census edges (type, confidence) |
|---|---|---|---|
| palestinian-church-pre-constantinian | from the Jews' last siege under Hadrian; its dated point is the tenth year of Commodus, about 189 | See the timeline, period 1. | Census edges from palestinian-church-pre-constantinian: imperial-juridical-christianity, influenced (Documented); hieronymian-ascetic-literary, influenced (Documented); aquileian-christianity, influenced (Documented). |
| antiochene-church-third-century | in the time of Gallienus and Aurelian, as Eusebius places the synods | See the timeline, period 1. | Census edges from antiochene-church-third-century: homoian-arian-christianity, gave rise to (Documented); anomoean-eunomian-christianity, influenced (Documented). |
| cappadocian-nicene-pastoral-monastic-tradition | date unknown; told in Gregory of Nyssa's Life of Macrina | See the timeline, period 2. | Census edges from cappadocian-nicene-pastoral-monastic-tradition: hieronymian-ascetic-literary, influenced (Documented); aquileian-christianity, influenced (Documented); armenian-christianity-conversion-era, influenced (Widely Accepted); anomoean-eunomian-christianity, argued against (Documented); pneumatomachian-current, argued against (Documented); apollinarian-christianity, argued against (Documented). |
| antiochene-exegetical-christianity-chrysostom-ce | from John's ordination at Constantinople, about 398 | See the timeline, period 3. | Census edges from antiochene-exegetical-christianity-chrysostom-ce: the-reformed-cities-zurich-and-geneva, influenced (Documented); lutheran-wittenberg-and-its-congregations, influenced (Documented); alexandria-catechetical, argued against (Documented); anomoean-eunomian-christianity, argued against (Documented). |
| byzantine-imperial-church-justinianic | from Chalcedon in 451 to the council of 553 | See the timeline, periods 3 and 4. | Census edges from byzantine-imperial-church-justinianic: cyrilline-miaphysite-egyptian-christianity, broke with (Documented); syriac-orthodox-west-syriac-christianity, broke with (Documented); montanism-the-new-prophecy, argued against (Documented); donatism, argued against (Documented); antiochene-exegetical-christianity-chrysostom-ce, argued against (Documented). |
| byzantine-imperial-church-heraclian-iconoclast | from Maximus's trial in 655 to the council of 787 | See the timeline, period 5. | Census edges from byzantine-imperial-church-heraclian-iconoclast: iconophile-byzantine-monasticism, argued against (Documented); melkite-arabic-christianity, argued against (Documented); byzantine-imperial-church-macedonian, continued as (Documented). |
| iconophile-byzantine-monasticism | date unknown for John of Damascus; the council of 787 defines the same teaching | See the timeline, period 5. | Census edges from iconophile-byzantine-monasticism: byzantine-imperial-church-macedonian, influenced (Documented); kievan-rus-christianity-1054-1240, influenced (Dominant Modern Reconstruction); athonite-and-comnenian-byzantine-monasticism, continued as (Inferential-Thin). |
| byzantine-imperial-church-macedonian | ending with the legates' bull of 1054 | See the timeline, period 6. | Census edges from byzantine-imperial-church-macedonian: byzantine-church-after-1054, continued as (Documented); cyrillo-methodian-slavic-christianity, gave rise to (Dominant Modern Reconstruction); athonite-and-comnenian-byzantine-monasticism, influenced (Dominant Modern Reconstruction). |
| cyrillo-methodian-slavic-christianity | about the middle of the ninth century, in Mouravieff's phrase | See the timeline, period 6. | Census edges from cyrillo-methodian-slavic-christianity: kievan-rus-christianity, influenced (Inferential-Thin). |
| kievan-rus-christianity | 988, in the year the Chronicle gives as 6496 | See the timeline, period 6. | Census edges from kievan-rus-christianity: kievan-rus-christianity-1054-1240, continued as (Inferential-Thin). |
| byzantine-church-after-1054 | from 1054 | See the timeline, period 6. | Census edges from byzantine-church-after-1054: latin-papal-church-gregorian, broke with (Documented); byzantine-church-palaiologan, continued as (Documented). Census edges into it: latin-papal-church-gregorian to byzantine-church-after-1054, argued against (Documented). |
| hesychasm-and-the-palamite-synthesis | 1347, by the Bonn edition's margin | See the timeline, period 7. | Census edges from hesychasm-and-the-palamite-synthesis: byzantine-church-palaiologan, influenced (Documented); muscovite-monastic-christianity, influenced (Documented); the-optina-elders-and-russian-ascetic-renewal, influenced (Documented). Census edges into it: athonite-and-comnenian-byzantine-monasticism to hesychasm-and-the-palamite-synthesis, influenced (Documented). |
| russian-church-stoglav-to-nikon | 1589, in Mouravieff's account | See the timeline, period 8. | Census edges from russian-church-stoglav-to-nikon: the-old-believers, gave rise to (Documented); russian-church-nikon-to-holy-synod, continued as (Documented). |
| russian-church-nikon-to-holy-synod | from 1655, in Mouravieff's account, to 1721 | See the timeline, periods 8 and 9. | Census edges from russian-church-nikon-to-holy-synod: the-old-believers, broke with (Documented); the-old-believers, argued against (Documented); the-optina-elders-and-russian-ascetic-renewal, gave rise to (Documented); russian-church-synodal-century, continued as (Documented). |
| the-old-believers | date unknown; told in Avvakum's account of Nikon's letter in Lent | See the timeline, period 8. | Census edges from the-old-believers: russian-church-nikon-to-holy-synod, argued against (Documented); old-believers-after-1815, continued as (Documented). |
| russian-church-synodal-century | 1839, the year in the catechism's title | See the timeline, period 9. | Census edges from russian-church-synodal-century: the-optina-elders-and-russian-ascetic-renewal, gave rise to (Documented); alaskan-mission-herman-veniaminov, gave rise to (Documented); the-russian-orthodox-church-council-patriarchate-and-reunion, continued as (Widely Accepted). |
| orthodoxy-after-1821-balkan-autocephalies | 1833 and 1850, in Fortescue's account | See the timeline, period 9. | Census edges from orthodoxy-after-1821-balkan-autocephalies: the-greek-church-and-the-ecumenical-patriarchate, continued as (Widely Accepted); orthodoxy-in-the-communist-balkans, continued as (Widely Accepted). |
| the-greek-church-and-the-ecumenical-patriarchate | 1920 to 1925, in the Stockholm report | See the timeline, period 10. | Census edges from the-greek-church-and-the-ecumenical-patriarchate: the-ecumenical-movement-and-the-wcc, influenced (Widely Accepted); the-ecumenical-movement-and-the-wcc, member of (Widely Accepted). |
| macrina-the-younger | date unknown | Gregory of Nyssa, Life of Macrina, cic/texts/gregory-nyssa_life-of-macrina_clarke1916.txt line 136 (see the timeline, period 2). | none cited |
| john-chrysostom | from his ordination, about 398 | Socrates, Church History VI.2 and VI.15, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml lines 17052-17053, 17109-17110, 18293-18304 (see the timeline, period 3). | none cited |
| nestorius | date unknown | Socrates, Church History VII.32, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml lines 20733-20756 (see the timeline, period 3). | none cited |
| justinian-i | date unknown, after the Nika rebellion | Procopius, Buildings I.1, cic/texts/procopius_buildings_stewart1888.txt lines 398-424 (see the timeline, period 4). | none cited |
| maximus-the-confessor | summer of 655, in Hefele's account | Hefele, History of the Councils, vol. 5, pp. 130-131, cic/texts/hefele_history-of-the-councils-v5-626-787_clark1896.txt lines 6683-6718 (see the timeline, period 5). | none cited |
| cyril-and-methodius | about the middle of the ninth century, in Mouravieff's phrase | Mouravieff, History of the Church of Russia, p. 8, cic/texts/mouravieff_history-of-the-church-of-russia_blackmore1842.txt lines 901-904 (see the timeline, period 6). | none cited |
| humbert-of-silva-candida | 1054 | Bull of excommunication, in Mirbt, Quellen zur Geschichte des Papsttums, no. 228, cic/texts/mirbt_quellen-zur-geschichte-des-papsttums-3e-aufl-deu-lat_1911.txt lines 9938-9990 (see the timeline, period 6). | none cited |
| gregory-palamas | 1347, by the Bonn edition's margin | John Cantacuzenus, History IV, cic/texts/cantacuzenus_historiarum-libri-iv-v3-grc-lat_schopen1832.txt lines 1413-1419 (see the timeline, period 7). | none cited |

No entry was added for Photius, Eusebius, Basil or Gregory of Nazianzus: no held line read for this card says what they did that is not already carried by a line or entry above, and Option A allows no entry on witness status alone.

## 5. Modern historians used, and how each page was read

- **Hefele, History of the Councils, vol. 5 (Clark, 1896; held).** Read at secs. 306 and 310 (pp. 95-96, 130-131; file lines 5004-5047, 6683-6718). I used the date 648 for the Typus as Hefele gives it (line 5004), the Typus's own words as he translates them (5045-5047), his summer 655 for the examination (6683-6685) and Maximus's answer as he gives it (6712-6718). Hefele's "No, not on the Emperor ; but only on a document which did not proceed from him" is quoted in two pieces, word for word. I did not read his account of the council of 680 or of 787; those lines rest on the council texts.
- **Hefele, History of the Councils, vol. 4, p. 289, as printed in the Nicene and Post-Nicene Fathers 14 (lines 22874-22883).** Read there only. The card says so.
- **Mouravieff, History of the Church of Russia (Blackmore, 1842; held).** Read at pp. 7-8 (lines 890-904), p. 128 (6001-6006), appendix p. 303 (13501-13524), pp. 204-207 (9248-9310, 9360-9381) and pp. 283-285 (12646-12706). Page numbers are from the running heads. Years 1589, 1655 and 1721 are his; the 1655 is a figure printed in the margin of his page (within lines 9248-9310). An Orthodox official of the Synod; Russia only.
- **Stanley, Lectures on the History of the Eastern Church, lecture 12, p. 380 (archive.org lectureseasternc00stanuoft; scan lines 22655-22700).** One sentence on Peter's change. In the scan, a marginal heading ("of the Pa-") and a footnote number break the phrase about abolishing the patriarchate, so only the two clean phrases are quoted and verified.
- **Fortescue, The Orthodox Eastern Church (1908; archive.org orthodoxeasternc00fortuoft).** Pp. 241-242 (scan lines 11680-11716) for 1453; pp. 312-313 (14801-14860) for 1833 and 1850. A Catholic priest who writes sharply of the Orthodox churches; each line says so. He is used only for dated facts about church government, not for the river's meaning. His whole account of Photius and Cerularius (chapters 4 and 5) was read for orientation and is not used, because he calls Photius "the Luther of the Orthodox Church" and the Eastern church "schismatical"; that is a critic's framing.
- **Platon, Present State of the Greek Church in Russia (Pinkerton, 1814; held).** Pp. 156-157 (lines 5758-5782). The date 1765 is Pinkerton's, in his memoir (146-149), and the card says so. Lines 1516-1553 of this file are Pinkerton's memoir, not Platon; none is used.
- **Not approved historians, used only as printers of documents:** Emhardt (decree of 1918 and Tikhon's words), Schaff (Philaret's Longer Catechism, its title and answers), Robertson (the title and a translator's note on the synod of 1672), Cross (the Primary Chronicle, with his bracketed 988), Clarke (Life of Macrina), Walford (Evagrius). Their own opinions are not used.

## 6. Claims left out for lack of a readable source

- Photius and his quarrel with Rome: no held old source read for this card (Photius's Library is a set of summaries; the Mystagogia edition is a Greek and Latin text with a Latin introduction I did not read through). Fortescue's chapter 4 was not used (critic's framing).
- The end of the image quarrel (843): no old source found. Fortescue dates the first Feast of Orthodoxy 842; the census ends the period in 843. The Theophanes Continuatus scan is column-garbled.
- The Fourth Crusade (1204), Athos and Athanasios, Kievan Rus' after 1054, Muscovite monasticism, the Union of Brest: no held readable source was found in the time given.
- Rycaut and Smith (Ottoman Greek church, 1679, 1680): the OCR is too poor to quote word for word.
- Doukas on 1453 and the Union of Florence: the held file is Greek with a Latin version; the Latin I found was the editor's index, not Doukas.
- Cyril of Scythopolis, Barsanuphius, Dorotheus, John Moschus (Judean desert): not read.
- Philokalia (1782), Paisius, Optina, Alaska, Kollyvades: files are Greek or Church Slavonic; not read.
- The Russian church after 1918 beyond the decree and Tikhon's reply, the Russian church abroad, the Paris school, American Orthodoxy: only in-copyright works or sources not held.
- Mogila's Orthodox Confession (1643): Schaff's introduction is a modern editor's account, so no line was written from it.

## 7. Open questions for the checker

1. Line P3.1 (John's ordination): Socrates's text gives consulates, not years; the translator's notes give 397 and 398. Card says "about 398", Widely Accepted. Is a translator's note enough?
2. Line P4.1 (Henoticon): the year 482 is only Walford's running head, and the book number of the chapters is Walford's table of contents (Book III). Is Widely Accepted right?
3. Line P7.1: the Bonn margin "A. C. 1347" appears on facing pages (lines 1326 and 1438); the one in the passage itself is OCR-garbled (1383 reads "1342"). Is 1347 safe?
4. Lines P10.1 and P10.2 use Emhardt, who is not on the approved list, as the printer of documents. If the checker rules this out, the two lines come out and the period shortens.
5. P8.5 (Dositheus): the year 1672 is on the translator's title. Robertson's note on the aim of the synod is credited to him and is in the `note`. Confirm that a translator's introduction may be named this way.
6. P9.1 and P9.2 give Mouravieff and Stanley on the same change. Different words and different speakers; the checker should confirm they are not one claim twice.
7. Period P1 `when` ends at Aurelian: Eusebius places the final synod in his reign (lines 41915-41930, 41936).
8. The short description says "known today as Orthodoxy": the census lane label is "Greek East & Orthodoxy" and the page's `FAM` common name is "Orthodox".
9. `legacy` leans on the census living evidence of the carrier entries. Wording was kept to what those entries say.
10. The origin record for lane 3 (Eusebius IV.5.3, lines 21229-21230) is the page's; line P1.1 of the card uses the same passage but adds the fifteen names and the circumcision.

## 8. Things I could not verify

- Hefele's own volume 4 for the opening of the council of 553 (read only as printed in NPNF 14).
- The translator's note at E 31004 (189) was read in the raw file; the notes at S2 17046 and 17110 (397, 398) were read in the raw file.
- Facing-page margin years in the Bonn Cantacuzenus (see open question 3).
- Stanley's book year 1861 comes from his preface date (March 6, 1861); the title page was not read.
- Years of the in-copyright works in `modernWorks` are from my own knowledge, not from a page I read; they are listed as further reading only.
- The two-fingers/three-fingers question itself: the card only reports what Nikon's letter and Mouravieff say.

