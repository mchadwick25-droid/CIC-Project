from common import F, C, M
AM = 'acta-sanctorum_martii-tomus-3-lat-grc_palme1865.txt'
EU = 'eulogius-cordoba_opera-with-alvarus-vita-eulogii-pl115-lat_migne1852.txt'
ST = 'nikephoros-cp_opera-with-vita-stephani-iunioris-pg100-grc-lat_migne1860.txt'
TS = 'theodore-studite_opera-omnia-pg99-grc-lat_migne1860.txt'
RP = 'russian-primary-chronicle_cross1930.txt'
Q = 'the-church-of-the-east-on-the-silk-road#0'
F(Q, 'minor', 'speaks about its own sources to the reader', '‘Abdisho of Nisibis lists among his works a disputation with the caliph al-Mahdi, but its text is not among the sources used here.',
  'A visitor cannot use this sentence. It reports the state of the Library, not the past.', 'mari-ibn-sulayman_de-patriarchis-nestorianorum-commentaria-pars-prior-ara-lat_gismondi1899.txt', '12982-12990', 'vixit itaque dominantibus Mahdi, Hadi, Rasid, Amin',
  '‘Abdisho of Nisibis lists among his works a disputation with the caliph al-Mahdi.')
C(Q, 'The five caliphs, the monks sent to Gilan and Dailom, the Gospel on the throne, David of Beth Sinaye', 'thomas-of-marga_book-of-governors-v2-english_budge1893.txt', '20122-20165; 21975-21990', 'Mari: lines 12936-12990. The exchange with Harun in Amr was not found in the scan and stays unchecked.')
C('the-church-of-the-east-on-the-silk-road#1', 'Olopun, 635, the prime minister, 638 and the decree, 699 and 713, the alms of I-sz’', 'malech_history-of-the-syrian-nation-and-old-evangelical-apostolic-church-of-the-east_1910.txt', '13680-13760; 13950-14000', 'Wylie’s English, printed in a later book. Every quotation is exact. The stone calls I-sz’ a priest, which the story leaves out.')
Q = 'melkite-arabic-christianity#0'
F(Q, 'blocking', 'deaths invented against an eyewitness',
  'They shot the deacon Sergius as he ran for help; they cut open old Patricius;',
  'Stephen tells both deaths, and neither is this. Sergius was slipping away so that torture could not make him give up the church’s hidden vessels. He was caught, refused to go back, bent his neck and was killed with a sword. Patricius was hiding in a cave with six others. He went out alone and gave himself up so that they would not be found, and he died in the smoke.',
  AM, '51690-51760; 51790-51860; 51880-51925', 'Haud equidem revertor … cervicem ultro inclinat … beatique viri cervicem percussit … ego pro vobis periculum hodie mortemque subeo',
  'Sergius knew where the church’s vessels were hidden. He slipped away so that he could not be made to tell, was caught, refused to go back, bent his neck and was killed with a sword. Patricius was hiding in a cave with six others. He walked out alone, so that they would not be found;')
F(Q, 'blocking', 'reverses its source',
  'They beat the monks to make them show the treasure; the monks, who had none, offered the church plate.',
  'They did the opposite. They offered their clothes and whatever was in their cells, refused to say where the church’s vessels were, and would not point out their leaders or the abbot Thomas. The raiders asked four thousand gold pieces.',
  AM, '51965-52050; 52125-52145', 'ecce quibus induimur vestimenta … abdita, inquiunt, ecclesie ex auro argentoque vasa',
  'They demanded four thousand gold pieces and the church’s hidden vessels. The monks offered their clothes and all that was in their cells. They would not say where the vessels were, or point out their leaders;')
F(Q, 'major', 'place and cause changed',
  'finally they drove some twenty monks into the cave that served as the monastery’s cistern, lit a fire of brushwood at the mouth, and let the smoke do the rest. Eighteen died there; two more died of their injuries.',
  'The cave was the monastery’s church. A narrow, blocked passage ran off from its sacristy, and the monks were forced into that. Twice they were called out through the flames, questioned and driven back. Eighteen died in the smoke. The nineteenth buried with them was Sergius, killed by the sword.',
  AM, '52165-52260; 52330-52350', 'numero decem et octo reperti … adjunxerunt ad ipsos decimum nonum Abbatem Ser- gium',
  'finally they forced the monks into a narrow, blocked passage behind the cave that was their church, lit a smoky fire of damp reeds at the mouth, called them out through the flames, questioned them and drove them in again. Eighteen died in the smoke. Sergius was buried with them, and the calendar counts twenty in all.',
  unc='The twentieth death was not found in the pages read; two leaves of the manuscript are missing.')
F(Q, 'major', 'invented motive', 'they did not flee to the fortified tower, he says, because the fathers would not leave the sick and old, and they did not resist',
  'Stephen gives other reasons, and no tower. The monks said they had left the world for Christ and would not run back to it, and they knew that if they left, their neighbors would burn the church and wreck the cells.',
  AM, '50935-51020', 'Non habemus muratas turritasque urbes … certum erat adfuturos cum omni diligentia ut ecclesiam comburerent',
  'they did not flee to the towns, he says, because they had left the world for Christ and would not run back to it, and because their neighbors would burn the church and wreck the cells if they went')
F(Q, 'minor', 'detail not in the source', 'had already attacked the laura once that month and been bought off',
  'They were not paid. They shot some thirty monks with arrows, broke into the cells, set fires, and left when they saw people coming and took them for help.',
  AM, '51245-51330', 'triginta circiter sauciati sunt', 'had already attacked the laura once that month, wounded about thirty monks with arrows, burned cells and fled when they thought help was coming')
C('melkite-arabic-christianity#1', 'The letter that prompted the book, the charge of idolatry, Edessa’s image', 'theodore-abu-qurrah_de-cultu-imaginum-ara-lat_arendzen1897.txt', '1379-1415; 3527-3545', 'The friend is named: Abba Yannah. The chapters on kings’ portraits were only sampled.')
C('coptic-christianity-under-early-islam#0', 'Makrizi through Renaudot, Eutychius, Bar Hebraeus on the two patriarchs', 'renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt', '17705-17730; 18160-18185', 'Eutychius: PG 111, lines 87138-87160. Bar Hebraeus: lines 21800-21860. Leaves out Renaudot’s report that Dionysius told the caliph the tax collectors’ cruelty had caused the revolt.')
M('coptic-christianity-under-early-islam#1', 'not_held', note='The Apocalypse of Samuel of Qalamun was not found in the Library.')
C('anglo-saxon-christianity#0', 'Coifi’s speech, the sparrow, the horse and spear, the temple', 'bede_ecclesiastical-history-english-people_giles1903.txt', '4895-4975', 'Close throughout.')
Q = 'anglo-saxon-christianity#1'
F(Q, 'minor', 'quotation changes what she asked', 'She asks for her prayers and for a letter in return: ‘I beg you not to disdain to send me a few words, so that I may keep them as a pledge of your affection.’'.replace('for her prayers', 'for his prayers'),
  'She asks for his words as a model to learn from, not as a keepsake. That is the point the story ends on: she wants to write better.', 'boniface_english-correspondence_kylie1911.txt', '4536-4550',
  'deign to correct the homely style of this letter, and to send me for a model some words of thine, which I crave eagerly to hear', 'She asks for his prayers. She asks him too to correct the plain style of her letter and to send her, as a model, some words of his own, which she longs to hear.')
C(Q, 'Dynne, Aebbe, the only daughter, the brother, the verses, Eadburga', 'boniface_english-correspondence_kylie1911.txt', '4508-4565', 'Apart from the finding. Rudolf’s Life was not found, so the burial was not checked.')
C('anglo-saxon-christianity#2', 'Kylie’s account, the oak, the oratory', 'boniface_english-correspondence_kylie1911.txt', '975-1015', 'Told through a 1911 introduction although the Library holds the primary text. Willibald (willibald_life-of-saint-boniface_robinson1916.txt, lines 2050-2085) has the cursing crowd and the advice of local converts, and would tell it better.')
Q = 'carolingian-reform-christianity#0'
F(Q, 'minor', 'speaks about its own sources to the reader', 'The letters’ own words are not in the Library’s copy.', 'A visitor cannot use this sentence. The summary before it is right.',
  'alcuin_opera-omnia-letters_migne-pl100-101_1863.txt', '117541-117546', 'conversioni Saxo- nuin impedimento fuisse censetur', '')
C(Q, 'The handing over, the number, one day, Verden; the tithe summary', 'annales-regni-francorum_kurze1895.txt', '4826-4831', 'The Capitulary was not reread.')
C('carolingian-reform-christianity#1', 'Bernard’s order to William; the younger son; the two executions as the editor gives them', 'nithard_historiarum-libri-iv_pertz-muller1907.txt', '2300-2312', 'Dhuoda: Bondurand’s edition, lines 924-960 and 1798-1840. Her chapters were sampled, not read through.')
Q = 'iconophile-byzantine-monasticism#0'
F(Q, 'major', 'leaves out the act he was jailed for',
  'He asked for a coin. Whose image was on it? The emperor’s. And if he threw it down and stamped on it, would he be punished for insulting metal or for insulting the emperor?',
  'Stephen drew the coin from his own hood. He asked whether he would be punished for stamping on it, was told yes, and then threw it down and stamped on it. That is why the emperor sent him to prison: for insulting the imperial image. The choice between “metal” and “the emperor” is not in the Life.',
  ST, '95694-95748', 'nummum extulit … conculcabo, paenas luam … Postea nummum projecit et cal- cavit',
  'He drew a coin from his hood. Whose image was on it? The emperor’s. If he threw it down and stamped on it, would he be punished? He would, they said. What punishment, then, waits for those who stamp on the image of Christ? And he threw the coin down and stamped on it.')
F(Q, 'major', 'manner of death changed', 'They tied a rope to his foot and hauled him along the Mese, the city’s ceremonial avenue, beating him until he died.',
  'He died just outside the prison, when one man struck him on the head with a beam from a fire pump. The mob then dragged the body through the streets.',
  ST, '96960-96985', 'per caput lanquam canem percutiens, subito interſecit',
  'They tied ropes to the chains on his feet and hauled him into the street, beating him. Outside the prison gate a man struck him on the head with a beam and killed him. The mob dragged the body on through the city.')
C(Q, 'The hearing, the 342 monks and their wounds, the mob, the pit', ST, '95670-95840; 96945-97200', 'Apart from the findings.')
Q = 'iconophile-byzantine-monasticism#1'
F(Q, 'minor', 'detail not in the source', 'carrying icons in full view of the palace', 'The Life says neighbors saw it, talk spread through the city and it reached the emperor.', TS, '23380-23392',
  'media in urbe ſamigerata, ad tyranni quoque aures pervenit', 'holding icons high. Neighbors saw it, and word reached the emperor')
C(Q, 'The procession, Bonita, the letter, the hundred lashes, Nicholas and the knife', TS, '23370-23400; 24160-24205; 24430-24445', 'Apart from the finding.')
C('cyrillo-methodian-slavic-christianity#0', 'Forty months, Venice, the ravens and the falcon, the reply, the churches in Rome, the death', 'vita-constantini_die-legende-vom-heiligen-cyrillus-in-denkschriften-wien-19-chu-lat-deu_duemmler-miklosich1870.txt', '20283-20430', 'Close throughout. Read in the Latin beside the Slavonic.')
Q = 'cyrillo-methodian-slavic-christianity#1'
F(Q, 'major', 'speech given to the wrong man', 'When the bishops became heated, he told them they were sweating like men arguing round a stove.',
  'The king said it, about Methodius. Methodius answered with a joke: a philosopher was once asked why he was sweating, and said he had been arguing with fools.',
  'ginzel_geschichte-der-slawenapostel-cyrill-und-method-deu-lat_1861.txt', '12352-12360', 'Ne fatigetis Methodium ineum, jam enim sudare coepit, ac si esset prope fornacem … Cum idiotis, inquit, disceptavi',
  'The king told the bishops to leave him alone: he was sweating as if he stood by a stove. Methodius answered that a philosopher was once asked why he was sweating. ‘I have been arguing with fools,’ he said.')
F(Q, 'minor', 'number', 'most of the Old Testament with two shorthand priests in eight months',
  'The Life says six months in this version, from March to 26 October, which makes about eight. It says all the books except Maccabees.',
  'ginzel_geschichte-der-slawenapostel-cyrill-und-method-deu-lat_1861.txt', '12471-12482', 'exceptis Maccabaeis, ex Graeca lingua in Slo- venicam , intra sex menses',
  'all the Bible except the books of Maccabees, with two priests who wrote fast, between March and October')
C(Q, 'The charge, the answer about Saint Peter, Swabia, two and a half years, the return', 'ginzel_geschichte-der-slawenapostel-cyrill-und-method-deu-lat_1861.txt', '12326-12385', 'Apart from the findings. The letters of John VIII were not found; those sentences were not checked.')
C('kievan-rus-christianity#1', 'The Gospel words, the wagons and the cry, the bandits, the bishops, the fines', RP, '10842-10895', 'Close throughout.')
Q = 'mozarabic-christianity#0'
F(Q, 'major', 'softens what one of them said',
  'Flora went to confess her Christianity, and Maria to denounce Islam as her brother had.',
  'Both denounced Islam. Eulogius has Flora call Muhammad a false prophet, an adulterer and a sorcerer before Maria speaks. The closing line, that she “chose to say in court who she was”, leaves this out too. It bears on the Christians’ quarrel over these deaths, which the story tells well.',
  EU, '67640-67664', 'scelerosumque dogmatistam vestrum pseudoprophelam , adulterum , maguin et maleficum esse proteslor',
  'Flora confessed Christ and went on to call Muhammad a false prophet, and Maria denounced Islam as her brother had.')
F(Q, 'minor', 'detail', 'Flora showed him the scars on her neck from the flogging.', 'The scars were on her head. The judge’s men had beaten her until the scalp was torn from the bone.', EU, '67386-67396; 67468-67474',
  'delicati illius verticis attrectavi', 'Flora let him touch the scars on her head from the flogging.')
C(Q, 'The Muslim brother, the first beating, the church of St Acisclus, the prison, the book written for them, 24 November', EU, '67321-67760', 'Apart from the findings.')
Q = 'mozarabic-christianity#1'
F(Q, 'minor', 'order of events', 'He pressed the church of Córdoba to stop them, and Bishop Reccafred of Seville obliged. He had Eulogius and other clergy arrested.',
  'The arrests came first, in 851. Eulogius was already in Reccafred’s prison when Flora and Maria were there that autumn, as the companion story says, and was freed five days after their deaths. The council came the next year.',
  EU, '67014-67018; 67738-67746', 'Quo tempore ab Reccafredo episcopo missus est', 'The year before, Bishop Reccafred of Seville had already had Eulogius and other clergy arrested. Now the emir pressed the church of Córdoba to stop them.')
C(Q, 'Leocritia’s hiding, the arrest, his answers to the judge, the sermon, the two dates', EU, '57500-57760', 'Apart from the finding. The council’s own terms were not reread.')
Q = 'cluniac-reform-monasticism#0'
F(Q, 'major', 'gives the author a view he denies', 'Odo does not seem to expect this to be believed literally; he wants a picture of a fighting man restrained by conscience.',
  'Odo expects doubt and answers it. He says it is certain that Gerald never wounded anyone and was never wounded, and that the men who laughed at the order came to admire it.',
  'odo-cluny_opera-with-john-of-salerno-vita-odonis-pl133-lat_migne1853.txt', '50246-50285', 'hoc certum conslat, quod nec ipse quemlibet unquam vulnerayerit',
  'Odo knows it sounds absurd, and says that Gerald’s own men thought so. But he insists that it is certain: Gerald never wounded anyone, and no one wounded him.')
C(Q, 'The order to fight with swords reversed, the victories, the hidden tonsure', 'odo-cluny_opera-with-john-of-salerno-vita-odonis-pl133-lat_migne1853.txt', '50240-50290; 52482-52536', 'Apart from the finding.')
Q = 'cluniac-reform-monasticism#1'
F(Q, 'minor', 'later identification given to the author', 'Jotsald means the volcanic Lipari, whose craters medieval people took for mouths of hell.',
  'Jotsald names no island. He says a rock in the sea between Sicily and Thessalonica, near places that throw out fire.', 'odilo-cluny_opera-with-jotsald-vita-odilonis-pl142-lat_migne1853.txt', '82286-82318',
  'gravissima eructantia ignis incendia', 'Jotsald does not name it, but says that places nearby threw out great fires, where souls were punished. Later readers thought of Lipari.')
C(Q, 'The storm, the hermit, the demons’ complaint, Odilo’s decree', 'odilo-cluny_opera-with-jotsald-vita-odilonis-pl142-lat_migne1853.txt', '82278-82385', 'Apart from the finding. The statute was not reread.')
M('st-thomas-christians-of-india#0', 'not_held', note='No text of the Kollam plates was found. Mackenzie (1901) describes them at second hand and gives four Hebrew signatures, as the story does.')
C('paulicians#0', 'The three envoys, the killings, the hundred thousand, Karbeas, the five thousand, Tephrike', 'theophanes-continuatus_historiae-byzantinae-scriptores-post-theophanem-pg109-grc-lat_migne1863.txt', '14934-15160', 'The end at Ephesus and in 878 was not rechecked.')
C('scandinavian-conversion-christianity#0', 'The king’s answer, the lots, the assembly, the old man’s speech', 'rimbert_anskar-the-apostle-of-the-north_robinson1921.txt', '4198-4355', 'Close throughout. A second assembly also had to agree.')
M('scandinavian-conversion-christianity#1', 'not_held', note='Heimskringla was not found in the Library. A violent story about a named king; worth acquiring.')
C('byzantine-imperial-church-heraclian-iconoclast#0', 'The charges, the evening visit, the three young men, the envoys from Rome', 'maximus-confessor_relatio-motionis-disputatio-bizyae-grc-lat_migne-pg90.txt', '6795-7035; 7495-7680', 'Close throughout. Strong.')
C('byzantine-imperial-church-heraclian-iconoclast#1', 'The bed before the altar, the candles, Naxos, Troilus, the ninety-three days, bread and the church of Peter', 'mansi_sacrorum-conciliorum-collectio-tomus-10-lat_welter-facsimile1901.txt', '87320-87345; 87630-87830; 88445-88475', 'Two columns are mixed in the scan; the scene on the terrace was sampled.')
Q = 'byzantine-imperial-church-macedonian#0'
F(Q, 'minor', 'reaction not in the source', 'with a patience that surprised his own clergy', 'The replies record no reaction from his clergy.', 'mansi_sacrorum-conciliorum-collectio-tomus-15-lat_welter-facsimile1902.txt', '45769-45778', 'quam rem nec divina lex , nec humana prorfus admittit', 'patiently')
C(Q, 'The revolt, two wives, torture and confession', 'mansi_sacrorum-conciliorum-collectio-tomus-15-lat_welter-facsimile1902.txt', '43528-43580; 44638-44650; 45768-45785', 'Apart from the finding. Not all 106 answers were read.')
Q = 'byzantine-imperial-church-macedonian#1'
F(Q, 'minor', 'who crowned her', 'Instead Leo married her, and had a palace priest crown her empress.',
  'Nicholas writes that Leo put the crown on her himself, with no priest: bridegroom and priest in one. A priest did bless the marriage, by the other account.',
  'nicholas-mystikos_epistolae-with-eutychius-alexandrinus-pg111-grc-lat_migne1863.txt', '14000-14014', 'lpse enim conjugi coronam imposuit, neque nobis, neque ullo de sacerdotibus',
  'Within three days Leo brought her back with imperial honors, married her and, Nicholas says, put the crown on her head himself.')
C(Q, 'The condition for the baptism, the broken oath, Nicholas’s pleading', 'nicholas-mystikos_epistolae-with-eutychius-alexandrinus-pg111-grc-lat_migne1863.txt', '13780-14065', 'Apart from the finding. The meeting at the door was not found in the Greek scan and stays unchecked.')
C('bagratid-armenian-christianity#1', 'The convent, the abbot, Chamich’s words', 'chamich_history-of-armenia-v2_avdall1827.txt', '4812-4822', 'Only the first part was checked. All its sources are modern. Chamich also tells how Gregory was accused over Chalcedon, which the story leaves out.')
C('syriac-orthodox-under-islam#0', 'The quarrel, the burning, the two tracts, the eleven and nine years, the return, the four months, the death', 'michael-the-syrian_chronique-tome2-livres-viii-xi-fra_chabot1901.txt', '36356-36424', 'Close throughout. Strong.')
C('syriac-orthodox-under-islam#1', 'The mission to Egypt, the rebels’ end, the pyramids', 'barhebraeus_chronicon-ecclesiasticum-vol1-lat_abbeloos-lamy1872.txt', '21795-21860; 22128-22145', 'The election and the garden scene were not reread.')
Q = 'makurian-nubian-christianity#0'
F(Q, 'major', 'leaves out the killing', 'The Nubians plundered the Muslims of Upper Egypt and came on toward Misr',
  'The accounts say they killed as well as plundered, and the story ends “without a battle”. Renaudot has “a great slaughter of the Muslims”. Abu Salih has them plunder, kill, take many prisoners and lay waste the towns.',
  'abu-salih_churches-and-monasteries-of-egypt_evetts1895.txt', '13476-13486', 'they plundered and slew, and took many prisoners, and laid waste many inhabited places in Upper Egypt',
  'The Nubians plundered and killed Muslims in Upper Egypt, took many prisoners, laid waste towns and came on toward Misr',
  sup='Renaudot, Historia (1713), lines 14812-14818. The matching chapter of the History of the Patriarchs is not in the volume held.')
C(Q, 'The numbers, the small horses, the thirteen kings, the envoy, the letter home', 'renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt', '14800-14840', 'Apart from the finding.')
C('makurian-nubian-christianity#1', 'The fourteen years, the heir sent, the caliph’s gifts, the cross, the altar, the bells', 'renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt', '18238-18315', 'Keeps Abu Salih and Renaudot apart.')
M('georgian-revival-tao-klarjeti#0', 'not_held', note='The Life of Grigol of Khandzta was not found; Peeters’s volume only cites it.')
Q = 'georgian-revival-tao-klarjeti#1'
F(Q, 'major', 'motive improved', 'Athanasius and John the Iberian told Tornike he must go, for the sake of the empire and of the church.',
  'The Life says they were afraid. They told him that if they did not obey the emperors, great anger would fall on them and on the monastery. They argued for a week, and took the blame for it on themselves.',
  'peeters_histoires-monastiques-georgiennes-in-analecta-bollandiana-36-37-lat-fra_1917-1919.txt', '1121-1132', 'gravem indignationem in nos et in monasterium contrahemus',
  'Athanasius and John the Iberian fell at Tornike’s feet and begged him to go. If they did not obey the emperors now, they said, great anger would fall on them and on the monastery. They argued for a week.')
C(Q, 'The three letters, the refusal, the twelve thousand horsemen, the spoils, the new monastery', 'peeters_histoires-monastiques-georgiennes-in-analecta-bollandiana-36-37-lat-fra_1917-1919.txt', '1094-1250; 1278-1288', 'Apart from the finding. The Library copy is Peeters’s Latin.')
