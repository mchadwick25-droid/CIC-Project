from common import F, C, M
B = 'bernard-clairvaux_opera-t1-pl182-lat_migne1879.txt'
Q = 'cistercian-monasticism#0'
F(Q, 'major', 'words given to the wrong witness', 'whoever touches them, he says, is as one who touches the apple of the Lord’s eye',
  'The letter to the peoples (363) and the letter to the archbishop (365) do not contain this image. It comes from the Hebrew chronicle, which reports Bernard as saying it aloud.',
  'joseph-ha-kohen_la-vallee-des-pleurs-emek-ha-bakha-fra_see1881.txt', '3746-3752', 'car les toucher, c\'est toucher à la prunelle de l\'œil de Jésus',
  'they are not even to be driven away', unc='The Hebrew source was read in Joseph ha-Kohen’s later retelling, in French. The Latin scans of both letters are poor, but were read through on this point.')
F(Q, 'minor', 'order of events', 'Bernard wrote at once to the archbishop of Mainz and to the people of the Rhineland.',
  'The archbishop wrote first, to complain of Radulf. Bernard answered him.', B, '59900-59912', 'suscepi; sed pro multitudine negotiorum brevis est',
  'The archbishop of Mainz wrote to Bernard to complain. Bernard answered him, and wrote also to the people of the Rhineland.')
C(Q, 'The three prohibitions, the ‘living words’, scattered not destroyed, Mainz, Radulf sent back to his cloister, no ransom taken', B, '59552-59580; 59895-60030', 'Apart from the findings. Radulf’s return is from Otto of Freising, quoted in the notes at 59954-59964.')
M('cistercian-monasticism#1', 'not_held', note='Canivez’s edition of the general chapter statutes was not found in the Library. The one sentence on what the lay brothers wanted rests on it.')
H = 'adam-eynsham_magna-vita-sancti-hugonis-lat_dimock1864.txt'
Q = 'carthusian-life#0'
F(Q, 'blocking', 'cause supplied by the story', 'At Stamford and at Northampton, and at Lincoln itself, crowds assembled to do what York had done. Hugh went to them.',
  'In this passage (Book IV, ch. 4) Adam does not say that the crowds were attacking Jews. He names no Jews and no year, and says he will leave out the causes of the riots because they would take too long. The places he names are the church of Lincoln, Holland and Northampton, not Stamford. Those who faced Hugh were clerks and laymen, knights and squires, and townsmen. The link with 1190 is made by modern historians.',
  H, '15058-15140', 'in Lincolniensi primum … deinde in Holandia, ac demum in Norhamtona … Horum si vellemus exprimere diffusius',
  'Adam tells how Hugh faced armed crowds in the church of Lincoln, in Holland and at Northampton. He says he will not stop to give the causes of these riots, and he does not mention the Jews. Some historians think that at least some of them were the attacks of 1190.',
  unc='The title and the closing lines on his protection of the Jews depend on the same link and need the same care. The rest of the Life was searched for the Jews; only the funeral mentions them, in a poor scan.', sup='The editor’s index and notes list the Jews only at the funeral.')
F(Q, 'major', 'quotation not found', 'rebuked them, and by ‘the authority of his words’ dispersed them; the Jews of Lincoln, sheltered in the castle, survived',
  'The quoted phrase was not found in the Life. Adam credits Hugh’s courage, the guard of angels and the armor of God’s power. The Jews in the castle do not appear in Adam.', H, '15078-15092', 'cujus magnanimi audacia … necnon et protegentium se angelorum custodia',
  'His companions ran and hid, some under the altar tables. Hugh stood alone among the drawn swords and rebuked the men who held them, and they gave way')
C(Q, 'Unarmed among swords, fearless in danger, the funeral lament of the Jews of Lincoln, the bone bitten at Fécamp', H, '15058-15150; 25596-25650; 29520-29530', 'Apart from the findings. The relic was a bone of Mary Magdalene, cut from its wrapping first.')
Q = 'carthusian-life#1'
F(Q, 'major', 'motive changed', 'Lincoln’s officers, Adam says, refused to touch the property of a man they revered',
  'They were the king’s officers, and Adam says they were afraid. They dreaded Hugh’s excommunication like a sentence of death.', H, '20748-20756', 'anathema vero illius',
  'Lincoln’s was not. The king’s own officers dared not touch it, Adam says, for they feared Hugh’s excommunication like a sentence of death')
F(Q, 'minor', 'scene filled in', 'The bishops, one by one, consented.', 'Only the archbishop and Richard, bishop of London, had spoken for the grant.', H, '20590-20610', 'necessitati exposituros pronuntiassent', 'The archbishop and the bishop of London spoke first, and promised everything they had.')
F(Q, 'minor', 'scene filled in', 'There was silence; then Herbert of Salisbury, emboldened, said the same.', 'There was no silence. The archbishop, his lips trembling with anger, turned and asked Herbert, who then agreed with Hugh.', H, '20684-20696', 'trementibus pro indignatione labiis',
  'The archbishop, his lips trembling with anger, turned to Herbert of Salisbury, who said the same as Hugh.')
C(Q, 'The three hundred knights, the duty owed only within England, both bishops condemned, the chapel at Roche d’Andely, the cloak, the kiss', H, '20566-20880', 'Apart from the findings. The three hundred knights were asked of the barons as a body.')
A = 'abelard_opera-pl178-lat_migne1885.txt'
Q = 'canons-regular-victorine-school#0'
F(Q, 'blocking', 'order of events reversed', 'In 1108 William resigned his archdeaconry and his chair and withdrew, with a few disciples, to a ruined chapel dedicated to St Victor on the left bank, to live as canons regular under the Rule of Augustine and, he intended, to teach no more. He taught anyway; Abelard followed him there to resume the attack',
  'In Abelard’s account the move came before the defeat. William became a canon and at once taught in public at the new house, as before. Abelard then came back to hear his lectures on rhetoric, and it was there that he forced William to give up his view of universals. The story makes the defeat the cause of the founding. Abelard gives another motive: people said William wished to look more religious and win promotion.',
  A, '7552-7615', 'solito publicas exercuit scholas … ad eum … reversus ut ab ipso rheloricam audirem',
  'By then William had already left his archdeaconry to live as a canon at a chapel of St Victor. People said, Abelard adds, that he hoped to look more religious and win promotion. He went on teaching there in public, and it was there that Abelard, who had come back to study rhetoric with him, forced him to change his view',
  sup='Lines 7541-7544 repeat the sentence in the notes.')
F(Q, 'blocking', 'conclusion rests on the reversed order', 'The house William founded in flight became within a generation the most influential school of theology in Paris under Hugh and Richard, with a tradition of learning ordered to contemplation that was, in part, the alternative to the disputatious culture that had broken its founder.',
  'William did not found the house in flight from Abelard; see the finding above.', A, '7552-7572', 'jirmlum iiromoveretur',
  'Within a generation, under Hugh and Richard, the house became one of the leading schools of theology in Paris.')
C(Q, 'William’s first and second views, the lectures that failed, the pressure on Abelard’s schools', A, '7552-7660', 'Apart from the findings.')
W = 'francis-assisi_writings-of-saint-francis_robinson1906.txt'
C('the-franciscan-movement#0', 'The Testament on the lepers, the Rule on the poor and the lepers, the order not to gloss', W, '3530-3555; 5366-5384; 5618-5640', 'Close. ‘Simply and without gloss’ depends on the manuscript followed.')
V = 'jacques-de-vitry_historia-orientalis-et-occidentalis-lat_1597.txt'
Q = 'the-franciscan-movement#1'
F(Q, 'major', 'reason left out', 'the sultan, Jacques says, listened, treated him with honor, and had him escorted back',
  'Jacques gives the reason: the sultan feared that some of his army would be converted and go over to the Christians. He adds that friars who spoke against Muhammad were beaten and driven out of the towns.',
  V, '19436-19446', 'metuens ne aliqui de exercitu',
  'the sultan, Jacques says, listened closely. Then, afraid that some of his own men would be converted, he had Francis taken back with every mark of respect')
C(Q, 'The unlettered man loved by God and men, his fearless crossing, the sultan’s request for prayer, the Rule on subjection', V, '19276-19460', 'Apart from the finding. Letter VI is not held (the Library volume has Letters I and II), so the lines on the crusaders and on soldiers joining the friars are unchecked. The Rule is in Robinson, lines 3829-3847.')
Q = 'the-franciscan-movement#2'
S = 'speculum-perfectionis_speculum-perfectionis-lat_sabatier1898.txt'
E = 'ehrle-denifle_archiv-literatur-kirchengeschichte-mittelalters-bd2-deu-lat_1886.txt'
F(Q, 'minor', 'wording of the decree', 'that wherever they could be found, in or outside the order, the brothers should try to remove them', 'The decree says outside the order.', E, '14820-14824', 'ubi inveniri poterunt extra ordinem',
  'that where they could be found outside the order, the brothers should try to remove them')
C(Q, 'The decree of 1266 and its reason', E, '14808-14828', 'Apart from the finding. The weeping at Bologna was not found: the Speculum (ch. 6) says he ordered the brothers out at once.')
D = 'acta-sanctorum_augusti-tomus-1-lat_1750.txt'
C('the-dominican-order#0', 'The famine, the books, the glosses in his hand, the dead skins, the men who followed his example, both witnesses', D, '95977-95992; 107994-108004; 108388-108408', 'Close throughout; the two sworn testimonies are kept apart. The life at 95977 matches the words given to Jordan, but its author was not confirmed. Strong.')
C('athonite-and-comnenian-byzantine-monasticism#0', 'The charge before the emperor John, eighty and a hundred and twenty monks, the grant, the dome, the dates, the Venice version', 'athos-monasteries_haupturkunden-fur-die-geschichte-der-athoskloster-ger-grc_meyer1894.txt', '1226-1242; 1350-1455; 5473-5476', 'Close, and careful about what it rests on. It leaves out that Athanasios rebuked Nikephoros for breaking his promise.')
M('athonite-and-comnenian-byzantine-monasticism#1', 'uncertain', note='The Combefis summary the story says it uses was not found by searching the Greek volumes. It may be there under another spelling.')
M('the-beguines#0', 'uncertain', file='cic/texts/porete_marguerite-in-revue-historique-54-fra_langlois1894.txt', work='Langlois, with extracts from the trial papers', note='Held in part: the theologians’ opinion (twenty-one names) and a summary of the sentence match the story. The tears of the crowd, the oath and the three churchmen are not in it. Langlois puts the burning of the book at Valenciennes before 1305.')
M('the-waldensians#0', 'not_held', note='Walter Map, De nugis curialium, was not found.')
M('maronite-christianity#0', 'uncertain', file='cic/texts/william-tyre_historia-rerum-in-partibus-transmarinis-gestarum-v2-lat-fra_rhc1844.txt', work='William of Tyre XXII.8', note='William’s part was checked at lines 26910-26932 and 26964-26975 and is correct. The bull of 1215, which is most of the story, was not found.')
M('military-religious-orders-templars-hospitallers#1', 'not_held', note='The continuator of Nangis was not found.')
I = 'innocent-iii_opera-t3-regesta-xiii-xvi-pl216-lat_migne1891.txt'
Q = 'cathars-albigensians#0'
F(Q, 'major', 'the legates’ own excuse left out', 'the legate’s letter calls it ‘divine vengeance’',
  'The same letter says that the leaders were still talking about how to free the Catholics in the city when the ribauds attacked without waiting for orders. The reader should have the claim, and know it is the legates’ own.',
  I, '10680-10700', 'dura tractaretur … ribaldi et aliivileset inermes personae, non exspectato mandato',
  'the legates’ letter calls it ‘divine vengeance’. It also claims that the leaders were still discussing how to save the Catholics when the camp followers attacked without waiting for orders',
  unc='Written by both legates, Milo and Arnaud Amaury. Caesarius and the Song were not found, so those lines are unchecked.')
C(Q, 'The demand to hand over the heretics, 22 July, a few hours, no regard for rank, sex or age, almost twenty thousand, divine vengeance', I, '10655-10705', 'Apart from the finding.')
M('cathars-albigensians#1', 'uncertain', file='cic/texts/doellinger_beitraege-zur-sektengeschichte-des-mittelalters-v2-lat-deu_1890.txt', work='Döllinger’s extracts from the Fournier register', note='Extracts of Pierre Maury’s confession are held (from line 9144), but only on doctrine. The preaching, the fasts and the two makers of the world match. His life, his arrest and his words on Bélibaste are unchecked.')
M('serbian-and-bulgarian-medieval-monasticism#0', 'not_held', note='Sava’s own Life of his father was not found. Domentijan’s later Life is held in Slavonic, in a poor scan, and does not settle Sava’s words.')
M('serbian-and-bulgarian-medieval-monasticism#1', 'uncertain', file='cic/texts/racki_bogomili-i-patareni-rad-viii-hrv_jazu1869.txt', work='Rački’s study, quoting the Synodicon', note='Only a modern study is held (lines 3341-3385). It dates the synod to 1210, names exile and prison as the penalties, and says that many Bogomils returned to the church, which the story leaves out. ‘Some to worse’ is not supported there.')
M('byzantine-church-after-1054#0', 'not_held', note='Neither Choniates nor Villehardouin was found. A story of rape and sacrilege; worth acquiring.')
P = 'pachymeres_de-michaele-et-andronico-palaeologis-v1-grc-lat_bekker1835.txt'
Q = 'byzantine-church-after-1054#1'
F(Q, 'major', 'punishment and person', 'the historian Manuel Holobolos, an orator who had been the emperor’s protégé, was led through the streets with a rope round his neck and sheep’s entrails in his mouth, and flogged',
  'Pachymeres calls him the church’s orator, not a historian. Ten people were roped together by the neck. The first two were loaded with sheep’s entrails, and Holobolos was struck on the mouth again and again with sheep’s livers. The emperor had already had his nose cut, for his loyalty to the boy emperor John.',
  P, '23134-23145', 'καὶ ἥπασε προβάτων κατὰ στόμα',
  'Manuel Holobolos, the church’s orator, had spoken against the union to the emperor’s face. He was beaten, then led through the city with nine others, roped together by the neck. He was loaded with sheep’s entrails and struck on the mouth with sheep’s livers',
  sup='The earlier mutilation: lines 23103-23113.')
F(Q, 'minor', 'kinship not in the source here', 'two of the emperor’s nephews had their eyes put out', 'Pachymeres calls them two brothers, Manuel and Isaac, sons of Raoul.', P, '28425-28470', 'coram ipso imperatore',
  'two brothers of the noble Raoul family had their eyes put out')
C(Q, 'The emperor’s case for the union, Meletios’s tongue, the blinded brothers', P, '21995-22090; 28440-28465; 28730-28740', 'Apart from the findings. The arrest of Eulogia, the monks of Athos and the burial were not reread; the Latin scan is poor.')
C('latin-papal-church-gregorian#0', 'The three days, bare feet and wool, the tears, ‘tyrannical cruelty’, the absolution, the written oath', 'mirbt_quellen-zur-geschichte-des-papsttums-3e-aufl-deu-lat_1911.txt', '10396-10480', 'Close throughout. ‘Wrote it up as a defeat’ is the story’s reading. The later events were not checked.')
MS = 'mansi_sacrorum-conciliorum-collectio-tomus-22-lat_welter-facsimile1903.txt'
Q = 'latin-papal-church-gregorian#1'
F(Q, 'minor', 'order of the canons', 'The canons that follow bar Jews from public office, order converted Jews prevented from returning to Jewish practice, and regulate Jewish moneylending.',
  'The canon on moneylending is 67, which comes before.', MS, '102985-102994', 'antequam ad Judzos quocumque titulo',
  'The canon before it regulates Jewish moneylending. The canons that follow bar Jews from public office and order that converted Jews be kept from returning to Jewish practice.')
C(Q, 'The reason, the error, dress, Moses, Holy Week, fine clothes, office, converts', MS, '102985-103110; 103250-103300', 'Apart from the finding. The canon also orders princes to punish those who blaspheme Christ, which the story leaves out.')
K = 'kievan-caves-paterik_paterik-kievskago-pecherskago-monastyria-chu_abramovich1911.txt'
Q = 'kievan-rus-christianity-1054-1240#0'
F(Q, 'major', 'two escapes made into one', 'he went to another town and did it there; she brought him back in chains and locked him up',
  'The binding, the locked room and the leg irons came after an earlier escape, when he left with pilgrims for the holy places. After the second escape, to the priest’s house in another town, she dragged him home with blows and threatened to bring him back bound.',
  K, '1430-1620', 'желЪза тяжка',
  'he had already run away once, with pilgrims bound for the holy places, and she had locked him up and put irons on his legs. Now he went to another town and baked there, in a priest’s house, until she found him and dragged him home with blows',
  unc='Slavonic, in a fair scan.')
F(Q, 'minor', 'age not found', 'At twenty-three he heard the words', 'Nestor gives no age here in the text held. He gives thirteen as the boy’s age when his father died.', K, '1660-1700', 'слыша',
  'Some time later he heard the words', unc='Read in one edition only.')
C(Q, 'The fields, the poor clothes, the mother’s strength and voice, the loaves, the poor, the refusals at Kyiv, Anthony’s cave, the four years', K, '1370-1900', 'Apart from the findings. His mother’s entry into the convent was not reread.')
R = 'russian-primary-chronicle_cross1930.txt'
Q = 'kievan-rus-christianity-1054-1240#1'
F(Q, 'major', 'the wrong care described', 'for two years fed him with his own hands, turned him, washed him',
  'Both texts say that for two years Isaac took no bread, water or other food. Theodosius washed and dressed him and prayed over him. Later, when Isaac would take bread only from another’s hand, Theodosius told the brothers to stop, so that he would learn to eat by himself.',
  R, '12866-12886', 'tasting neither bread nor water nor any other food',
  'for two years washed him and dressed him with his own hands, while Isaac lay deaf and dumb and, the story says, ate nothing',
  sup='The Paterik (Discourse 36) agrees.')
F(Q, 'minor', 'the wrong person', 'was beaten by the cellarer for it', 'He was beaten by the prior, Nikon, and by the parents of the young people.', R, '12915-12922', 'he suffered blows from the Prior Nikon as well as from the parents of', 'was beaten for it by the prior and by the children’s parents')
C(Q, 'The merchant, the goatskin, the narrow cell, seven years, the false Christ, the dance, the kitchen, the fool', R, '12802-12960', 'Apart from the findings. One loaf every other day is in the Paterik; the Chronicle has one a day.')
M('armenian-cilicia#0', 'not_held', note='Neither the letters of Nerses nor Theorianos was found. Chamich’s modern summary (v2, lines 9684-9720) agrees on the outline.')
X = 'michael-the-syrian_chronique-tome3-livres-xii-xxi-fra_chabot1905.txt'
Q = 'syriac-renaissance#0'
F(Q, 'blocking', 'an admission the source does not make', 'He had written into his history the reasons Theodore’s supporters gave — that Michael was autocratic, that he favored his own monastery, that he had refused to consecrate bishops the eastern dioceses wanted — alongside his own answer that the whole thing was ambition bought with bribes. A patriarch who records the case against himself in his own chronicle is unusual in any tradition; the Syriac church preserved his account and made him a saint.',
  'Michael records no such case. He says the four bishops had private grievances, two of them over sees they wanted and two over excommunication, and that Theodore wrote slanders against him, which he does not describe. What he does record against himself is that his own sins had let this happen, and that he twice tried to resign.',
  X, '18454-18520; 18533-18545', 'les ruses et les machinations … qu\'à cause de mes péchés',
  'Michael gives his opponents no hearing. The bishops, he says, wanted richer sees or had been excommunicated, and Theodore bought his friends with promises of gold. But he also writes that his own sins had brought this on the church, and that he twice asked to lay down his office. The bishops would not let him.',
  unc='Read in Chabot’s French.')
F(Q, 'major', 'imprisonment and escape', 'He had Theodore seized and imprisoned in a fortress; Theodore escaped, or was released by a sympathetic monk, and fled to Damascus, where he presented himself to Saladin',
  'There is no fortress and no helpful monk. The people of Dara seized Theodore and the synod deposed him. Michael took him back, gave him a monk’s habit and a cell in the monastery of Mar Barsauma, and Theodore let himself down the wall by a rope. Saladin sent him away.',
  X, '18555-18608', 'il fabriqua des cordes',
  'Theodore was seized at Dara and deposed by a synod. Michael took him back as a monk and gave him a cell at Mor Barsauma. One night Theodore made ropes, climbed down the wall and fled to Damascus, where he offered Saladin gold and was sent away',
  unc='The volume of Bar Hebraeus that covers Michael was not found. The fortress could come from there; Michael’s own account has none.')
C(Q, 'The year, the four bishops at Amid, the paid governor, Jerusalem, the catholicos, Levon, the thirteen years', X, '18416-18695', 'Apart from the findings.')
Y = 'yahballaha-sauma_monks-of-kublai-khan_budge1928.txt'
Q = 'church-of-the-east-under-the-mongols#1'
F(Q, 'blocking', 'the main event left out and reversed', 'the Christians in the citadel would not surrender to the besiegers on the governor’s word, having seen what happened to those who did; the governor’s troops joined the siege',
  'Some did surrender, and on the catholicos’s own word. In late June he carried up the king’s order that no one would be harmed. About a hundred and fifty men came down at dawn, unarmed, with their wives and children. The men were killed, and the women and children were taken captive.',
  Y, '11275-11330', 'fifty men more or less, besides women and children',
  'many in the citadel would not come down. In late June the catholicos himself carried up the king’s promise that no one would be harmed. About a hundred and fifty men came down at dawn, unarmed, with their wives and children. The men were killed, and the women and children were taken captive')
F(Q, 'major', 'where he was, and a quotation', 'Yahballaha, who had been held in the town during the assault, ‘wept and could not be comforted’; he went back to Maragha, gave up all further dealings with the court, and died in 1317.',
  'For weeks before the massacre he was shut in the starving citadel with the people. He left it in June, walking past the bodies. The quoted words were not found; the nearest are his words from Lamentations, ‘there is none to console me’. He then went to the king, who gave him the cup and asked him nothing. He vowed never to go back, but later accepted a yearly pension from the king.',
  Y, '11376-11384', 'is none to console me',
  'Yahballaha had been shut in the starving citadel himself. He came down in June past the bodies of his people. ‘There is none to console me,’ he said, in the words of Lamentations. He went to the king, who gave him the cup and asked him nothing. He went back to Maragha, said he was weary of serving the Mongols, and died in 1317.',
  sup='The king’s silence: lines 11805-11830. The pension: lines 11862-11868.')
F(Q, 'major', 'who went to the court', 'Yahballaha went to the Mongol governor and to the Ilkhan Öljeitü’s court to plead',
  'Yahballaha was a prisoner. It was the metropolitan of Erbil who went to the court, twice.', Y, '10975-10995; 11050-11075', 'Now the aforementioned Metropolitan was not',
  'Yahballaha, held by the Mongol governor, sent the metropolitan of Erbil to the Ilkhan Öljeitü’s court to plead')
F(Q, 'minor', 'the ending', 'The History ends with his burial and a lament for a church that had been, within living memory, the confidant of khans.', 'It ends with his burial and a prayer. The lament is for Erbil, earlier, and blames the Christians’ own sins as well.', Y, '11880-11895', 'And to God be glory, and honour, and praise', 'The History ends with his burial and a prayer.')
C(Q, 'The clashes, the churches of the lower town, 1 July 1310, the killing and the captives', Y, '10240-11780', 'Apart from the findings. The mob at Maragha is in earlier chapters and was not reread.')
AK = 'anna-komnene_alexias-grc_reifferscheid1884.txt'
Q = 'balkan-bogomil-continuation#0'
F(Q, 'minor', 'place', 'two pyres were built in the Hippodrome, one with a cross set up beside it', 'Anna puts the two pyres at the polo ground, the Tzykanisterin. Only Basil’s own fire was in the Hippodrome.', AK, '25336-25340', 'Τζυκανιβτηρίν',
  'two pyres were built at the polo ground, one with a cross set up beside it')
C(Q, 'The feigned discipleship, the shared table, the hidden secretary, the curtain, the choice of fires, Basil’s burning, Zigabenos', AK, '25070-25470', 'Apart from the finding. That the crowd took the clean burning as a sign is not said; and some prisoners recanted, while others died in prison.')
FU = 'rhc-historiens-occidentaux_t3-fulcher-robert-raymond-gesta-francorum-lat_academie1866.txt'
Q = 'latin-church-of-outremer#0'
F(Q, 'blocking', 'explanation not in the source', 'He also records the explanations that were offered: that the Latins had sinned in seizing the city’s churches and their revenues from the eastern Christians, and that the Greek and Syrian clergy, expelled from the Sepulchre, had been the ones whose prayers God had always answered.',
  'Fulcher says nothing of the kind. In his account the Greeks and Syrians are in the church, weeping and praying for the fire. The explanation he records is the reverse: the fire had been needed to save the few Greek and Syrian Christians from the pagans, and now that the Franks protected them it might never come again. The nearest text to the story’s claim is by an Armenian, Matthew of Edessa.',
  FU, '29945-29962', 'nunquam amplius ignis, ut solitus erat',
  'He also records the explanation the wiser clergy offered. The fire had once been needed to protect the few Greek and Syrian Christians from the pagans. Now that the Franks guarded the city, perhaps it would never come again. All that time the Greeks and Syrians were in the church, weeping and praying for it.',
  unc='The editors found this passage in only one manuscript of Fulcher (L) and one early print.', sup='Matthew of Edessa, Dulaurier 1858, lines 10432-10446, blames the sins of the Franks and their clergy.')
F(Q, 'major', 'order of events', 'the decision, late in the day, to process barefoot to the Temple, weeping and confessing, and back. The patriarch dismissed the people. The next morning, Easter Sunday, while the clergy were preparing to celebrate without it, the fire appeared in one lamp and then in others',
  'The procession was on Easter morning. The patriarch sent everyone home on Saturday night and kept the church empty. On Sunday there was still no fire. The king and people then walked barefoot to the Temple, and as they came back they were told that one lamp was alight.',
  FU, '29985-30018', 'pedibus nudis ad Templum dominicum … ignem desideratissimum jam in lampade una',
  'the patriarch’s order, at nightfall, that everyone should leave and the church stand empty. On Easter morning there was still no fire. The king, the clergy and the people walked barefoot to the Temple to pray. As they came back to the church they were told that one lamp was alight, and later that day two more were')
C(Q, 'Fulcher’s presence, the crowd, the hours of waiting, the fear, the joy', FU, '29880-30060; 39400-39560', 'Apart from the findings. Gregory IX’s ban was not checked.')
J = 'jacques-de-vitry_briefe-in-zeitschrift-fuer-kirchengeschichte-14-lat-deu_rohricht1894.txt'
Q = 'latin-church-of-outremer#1'
F(Q, 'major', 'list not in the source', 'Acre, he says, was ‘a monster with nine heads’: Latins, Greeks, Syrians, Jacobites, Armenians, Nestorians, Maronites, Georgians and Muslims, each with their own churches, rites and quarrels.',
  'The letter does not give this list. After the nine heads it describes Jacobites, Syrians, Nestorians, Georgians, Armenians, the communes of Genoa, Pisa and Venice, the Pullani, foreign criminals and the clergy. It does not name Greeks, Maronites or Muslims among them.',
  J, '6283-6420', 'monstrum … Nestorianos, Georgianos … Hü soll, compunctis aliis',
  'Acre, he says, was ‘a monster with nine heads’, all at war with each other. He goes on to describe Jacobites, Syrians, Nestorians, Georgians and Armenians, the merchants of Genoa, Pisa and Venice, the Latins born in the East, foreign criminals, and the clergy.')
F(Q, 'major', 'who was worst', 'The Latin settlers — the Pullani, born in the East — he found the worst',
  'The letter says that the last and worst of all were the clergy, ‘scribes and Pharisees’ who took the milk and wool of the sheep and did not care for souls. They went on resisting him when the others repented.',
  J, '6386-6400', 'aliis deterius genus hominum',
  'The city’s clergy, he says, were the worst of all: they took the milk and wool of the sheep and cared nothing for their souls. The Latin settlers — the Pullani, born in the East — were little better')
F(Q, 'major', 'outcome left out', 'He also describes his own despair: the fortified city of merchants, its brothels, its indifference.',
  'The letter goes on to say that the city turned: people came to him day and night, weeping, to confess, and many took the cross.', J, '6440-6462', 'pec- cata sua cum cordibus',
  'He also describes his own fear at the city’s murders, poisoners and brothels. Then, he says, it changed: people came to him day and night, weeping, to confess.')
C(Q, 'The nine heads, preaching in the street and by interpreter, the correction of the Jacobites, the slaves refused baptism, the brothels', J, '6283-6480', 'Apart from the findings. Letter V and the later chapters of the Historia were not read in full. The letter speaks of slaves, not only children.')
RE = 'renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt'
Q = 'coptic-christianity-fatimid-to-mamluk#0'
F(Q, 'major', 'place and setting', 'forced him to a synod at the citadel in the presence of the sultan’s officers', 'The fourteen bishops met in a church in Cairo, in Haret Zuwaila. The hearing before a Muslim emir and judges was a later one. Earlier the patriarch had been held in the prison of the citadel.',
  RE, '34903-34912', 'regione mariti- … quatuordecim', 'forced him to a synod of fourteen bishops in a church in Cairo')
F(Q, 'major', 'terms of the canons', 'and setting up a council of bishops and notables to oversee the church’s finances', 'Renaudot’s long summary has no such council. The bishops were to meet once a year with the patriarch, and learned bishops were to help him draw up a digest of the law.',
  RE, '34968-34974', 'quotannis femel convenirent apud Patriarcham', 'and calling the bishops to meet with him every year', unc='Renaudot says he gives only part of a long document.')
F(Q, 'major', 'sentence not passed', 'was suspended by a second synod in 1240, and died in 1243 still in office', 'The bishops of 1240 signed that the charge of simony was true, but he was not suspended. He signed new terms and stayed in office. In a later hearing the emir let him go for a payment of fifteen hundred gold pieces. He died in a monastery, shunned by the best of his church.',
  RE, '35300-35470', 'pecuniam pro ordi', 'was found guilty of simony by eleven bishops in 1240, signed new promises, kept his office by paying, and died in 1243, shunned by the best of his own church')
C(Q, 'The long vacancy, the payment to the sultan, the prices of ordinations, the metropolitan of Jerusalem and the Syrian patriarch’s protest, al-Safi', RE, '34576-34840; 34903-35580', 'Apart from the findings. Read in Renaudot’s Latin summary of the History, not the Arabic.')
for k in '''palestinian-church-pre-constantinian#0 palestinian-church-pre-constantinian#2 gallic-nicene-episcopate#0 pelagianism#0 homoian-arian-christianity#0 anomoean-eunomian-christianity#0 apollinarian-christianity#0 apollinarian-christianity#1 chalcedonian-monasticism-judean-desert-and-gaza#0 early-benedictine-italian-monasticism#1 merovingian-gallic-christianity#2 insular-irish-monastic-christianity#2 aksumite-christianity#0 gothic-and-vandal-homoian-christianity#1 byzantine-imperial-church-justinianic#0 latin-africa-under-byzantium#0 bagratid-armenian-christianity#0 late-anglo-saxon-christianity#0 late-anglo-saxon-christianity#1 the-dominican-order#1 military-religious-orders-templars-hospitallers#0 the-georgian-golden-age#0 syriac-renaissance#1 church-of-the-east-under-the-mongols#0'''.split():
    M(k, 'w4', verdict='w4', note='W4 drafted a correction; not repeated here.')
