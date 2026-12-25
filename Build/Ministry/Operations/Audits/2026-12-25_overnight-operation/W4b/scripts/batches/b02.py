from common import F, C, M
AR = 'langlois_collection-historiens-armenie-tomes1-2-fra_1867-1869.txt'
AM = 'npnf210_ambrose-select-works-letters.xml'
SS = 'npnf211_sulpitius-severus-vincent-lerins-cassian.xml'
JE = 'npnf206_jerome-principal-works.xml'
C('palestinian-ascetic-monasticism-early#0', 'Italicus, his rival, Hilarion’s advice, the cup of water, the race, the shout', JE, '30437-30476', 'Apart from the two minor findings.')
F('palestinian-ascetic-monasticism-early#0', 'minor', 'title names the wrong job', 'The Christian Charioteer of Gaza Asks the Monk for Help',
  'Italicus did not drive. Jerome says he kept the horses and that his charioteers were sprinkled too.', JE, '30437-30466', 'He was a Christian and kept horses for the circus', 'The Christian Racehorse Owner of Gaza Asks the Monk for Help')
F('palestinian-ascetic-monasticism-early#0', 'minor', 'sharper than the source', 'a good many of the spectators asked for baptism',
  'Jerome says only that this victory and later ones caused many to turn to the faith. He names no request for baptism. He also says the losing side demanded that Hilarion be put to death as a Christian magician.', JE, '30472-30478',
  'This decisive victory and several others which followed in successive games of the circus caused many to turn to the faith.', 'this win and several more in later races brought many people to the faith, though the losing side wanted Hilarion put to death as a Christian magician')
M('armenian-christianity-conversion-era#0', 'uncertain', 'cic/texts/langlois_collection-historiens-armenie-tome2-fra_1869.txt', 'Koriwn, Life of Mashtots, in French',
  'Held only in the short form of the Life, in Émine’s French (lines 3427-3860). The story follows the longer form: its quotation about the “holy right hand”, the welcome outside the city and the first sentence of Proverbs are not in the short one, which says only that translation began with Proverbs. Nothing in the short form contradicts the story.')
F('armenian-christianity-conversion-era#1', 'major', 'order of events reversed, and killings the text does not tell',
  'the king was baptized; and then, the same text says, king and bishop went together with the army through the country pulling down the temples of Anahit, Vahagn and Aramazd, killing priests who resisted, and giving the temple lands to the church',
  'The temples come first. The king and army pull them down, the text says, while Gregory is not yet a priest. Gregory is then ordained at Caesarea and baptizes the king in the Euphrates. In the text it is demons who fight back. Priests are handed over to serve the church with the temple lands, and at Vahagn’s temple they are destroyed by a miraculous wind, not by soldiers.',
  AR, '22135-22150; 22300-22330; 23700-23718; 24040-24050', 'Puis le roi alla lui-mème avec toute l’ar- mée de la ville de Vagharschabad … Le terrain, les ministres, avec les prètres puiens et leurs biens, furent donnés pour le service de … les ministres païens ct leurs sectaires furent anéantis … il les baptisa tous',
  'then, the same text says, before anyone was baptized, king and army went through the country with Gregory pulling down the temples of Anahit, Vahagn and Aramazd. The text has demons fight back in armor. It says the temple lands, and even the priests, were handed over to the church. Only afterward was Gregory ordained, and he baptized the king in the Euphrates',
  unc='Read in Langlois’s French, which is shortened in places. The Armenian was not read.')
C('armenian-christianity-conversion-era#1', 'The flight from Diocletian, the struggle, the killings, the boar, the sister, the thirteen years in the pit', AR, '18640-18800; 19600-19770; 20230-20325; 20430-20440', 'Apart from the finding. The text itself says both thirteen and fifteen years.')
C('aksumite-christianity-conversion-era#0', 'The address, the command, the charges against Athanasius', 'npnf204_athanasius-select-works-letters.xml', '36103-36178', 'Apart from the finding.')
F('aksumite-christianity-conversion-era#0', 'minor', 'disputed date stated as fact', 'the church Athanasius had consecrated a bishop for twenty-five years earlier',
  'The date is disputed. Rufinus puts the consecration at the start of Athanasius’s time as bishop. The editor of the letter in the Library thinks it was recent, because the emperor’s demand makes little sense otherwise.',
  'npnf204_athanasius-select-works-letters.xml', '5676-5688', 'the letter of Constantius (p. 250) is most natural if the consecration of Frumentius were then a comparatively recent matter',
  'the church Athanasius had consecrated a bishop for, either twenty-five years earlier or only recently', conf='Contested')
F('antiochene-exegetical-christianity-chrysostom-ce#0', 'minor', 'details not in the source', 'the household to run, the lawsuits, the servants’ contempt, the family pressure',
  'She speaks of lazy and dishonest servants, scheming relatives and harsh tax collectors. She mentions no lawsuits and no contempt.', 'npnf109_chrysostom-priesthood-ascetic-homilies-statutes.xml', '2566-2582',
  'she has to correct the laziness of servants, and to be on the watch for their rogueries, to repel the designs of relations, to bear bravely the threats of those who collect the public taxes', 'the lazy and cheating servants, the scheming relatives, the threats of the tax collectors')
C('antiochene-exegetical-christianity-chrysostom-ce#0', 'Basil’s plan, the bedroom, the tears, the plea, that he stayed', 'npnf109_chrysostom-priesthood-ascetic-homilies-statutes.xml', '2549-2622', 'Apart from the finding.')
M('antiochene-exegetical-christianity-chrysostom-ce#1', 'not_held', note='The homilies against the Judaizers were not found in the Library. A sensitive text; worth acquiring.')
C('jerusalem-liturgical-pilgrimage-christianity#0', 'The chair, the table, the casket, the guard, the bite', 'egeria_pilgrimage-of-etheria_mcclure-feltoe1919.txt', '5030-5135', 'Close throughout.')
F('ambrosian-milan-standalone#0', 'major', 'claim credited to the wrong letter and moved to another person',
  'The Homoians said the whole thing was staged — that the bones were nobody’s, the blind man paid — and Ambrose, in his letter, reports their objection in order to scorn it.',
  'In the letter the Arians say three things: these are not martyrs, the blind man was not healed, and the cries of the demons are made up. No one mentions money. That charge is in Paulinus’s later Life, and it is about people paid to act possessed, not about the blind man.',
  AM, '42945-42960; 43022-43030', 'And the Arians say: “These are not martyrs, and they cannot torment the devil, nor deliver any one,” … They deny that the blind man received sight',
  'The Homoians, Ambrose reports in his letter, said that these were not martyrs, that the blind man had not been healed, and that the cries of the possessed were made up. His biographer Paulinus adds that people at court said he had paid men to act possessed.',
  sup='Paulinus, Life of Ambrose 15 (paulinus-milan_vita-ambrosii_kaniecka1928.txt, lines 3671-3676): “pecunia comparasse homines, qui se uexari ab immundis spiritibus mentirentur”.')
C('ambrosian-milan-standalone#0', 'The request, the digging, the bones and blood, the blind man', AM, '42720-42752; 42960-42972', 'Apart from the finding. The handkerchief is Augustine’s detail (npnf101, line 13803); Ambrose says the hem of the martyrs’ robe.')
F('priscillianist-asceticism#0', 'major', 'leaves out what complicates it',
  'Martin of Tours and Ambrose of Milan broke communion with every bishop who had touched the case',
  'Martin gave way once. To stop more killing in Spain and save two men, he took communion with Ithacius’s party at Trier for one day. Sulpicius says he wept over it and believed it had weakened his power to heal.',
  SS, '5183-5216', 'He pledges himself that, if these people were spared, he would communicate … Martin took part in the communion of that day, judging it better to yield for the moment, than to disregard the safety of those over whose heads a sword was hanging.',
  'Martin of Tours refused communion with the bishops who had pressed the case. He gave way for a single day, to save lives in Spain, and grieved over it ever after. Ambrose of Milan refused it too',
  unc='The words on Ambrose were not rechecked against his letters.', sup='Sulpicius Severus, Dialogues III.11-13.')
F('priscillianist-asceticism#0', 'minor', 'count left short', 'he and four companions, including the wealthy widow Euchrotia, were beheaded, and others were exiled',
  'Two more were beheaded at the trials that followed.', SS, '11685-11700', 'Asarivus, and Aurelius the deacon, were condemned to be beheaded',
  'he and four companions, including the widow Euchrotia, were beheaded. Two more were beheaded after later trials, and others were exiled')
C('priscillianist-asceticism#0', 'The charge, the confession, the bodies, the oath, Ithacius and Idacius afterwards', SS, '11640-11736', 'Apart from the findings.')
C('homoian-arian-christianity#1', 'The journey, the testament, the creed clause by clause', 'auxentius-durostorum_epistula-de-fide-vita-obitu-wulfilae_kauffmann1899.txt', '15260-15325', 'The Latin is close to the English given. Apart from the finding.')
F('homoian-arian-christianity#1', 'minor', 'overstatement', 'The Gothic Bible does, in one purple codex at Uppsala.',
  'It survives in several books. The purple codex has only Gospels. Most of Paul’s letters come from the palimpsests of Bobbio, now at Milan.', 'wulfila_gothic-bible-v1-got_streitberg1908.txt', '1402-1450',
  'auf der ambrosianischen Bibliothek zu Mailand … sämt- liche paulinischen Briefe', 'The Gothic Bible does, in part: Gospels in a purple codex at Uppsala, and letters of Paul under later writing in books now at Milan.')
C('melitian-schism#0', 'The dinner, the soldiers, the store-rooms, the beating, the hostel, the bread', 'bell_jews-christians-egypt-meletian-papyri_1924.txt', '4682-4722; 4735-4764', 'Strong.')
C('council-of-nicaea-325#0', 'Constantine’s hearing, the added word, “It seemed good”', 'npnf201_eusebius-church-history-life-of-constantine.xml', '64498-64520', 'Athanasius: npnf204, lines 56536-56546. The banquet and signatures were not reread.')
