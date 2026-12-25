from common import F, C, M
SO = 'npnf202_socrates-sozomen-ecclesiastical-histories.xml'
SEV = 'severus-al-muqaffa_history-patriarchs-coptic-church-v1_evetts1904.txt'
JE18 = 'john-ephesus_lives-eastern-saints-po18_brooks1924.txt'
AB = 'persian-martyr-acts_ausgewahlte-akten-persischer-martyrer-bkv22-deu_braun1915.txt'
L2 = 'langlois_collection-historiens-armenie-tome2-fra_1869.txt'
UK = 'brosset_deux-historiens-armeniens-kiracos-oukhtanes-fra_1870.txt'
GT = 'gregory-tours_history-of-the-franks-v2_dalton1927.txt'
GG = 'gregory-great_dialogues_gardner1911.txt'
NG = 'npnf213_gregory-great-ephraim-syrus-aphrahat.xml'
GI = 'gildas_de-excidio-britanniae-lorica-penitential-lat-eng_williams1899.txt'
P = 'cyrilline-miaphysite-egyptian-christianity'
C(P + '#0', 'Every sentence', SO, '19530-19585', 'Careful on Cyril’s part in it. Strong.')
C(P + '#1', 'The order of events as Socrates gives it', SO, '20870-20945', 'Rests on Socrates alone. He has Nestorius’s friends depose Cyril before John came.')
C(P + '#2', 'The three summonses, the date, the reasons; the break with Proterius', 'npnf214_seven-ecumenical-councils.xml', '20070-20092', 'Zachariah III.2 also checked (lines 2536-2545).')
C(P + '#3', 'The riot, the fire, the election, the killing, the petition, the other account', 'evagrius-scholasticus_ecclesiastical-history_walford1846.txt', '3372-3384; 3612-3655', 'Says where each report comes from. Strong.')
C(P + '#4', 'The torture and drowning of Mennas, Amr’s letter, the return, Amr’s welcome', SEV, '43556-43582; 44580-44595; 44665-44690', 'John of Nikiu: lines 12005-12008.')
Q = 'syriac-orthodox-west-syriac-christianity#0'
F(Q, 'major', 'invented motive', 'He dressed in a ragged horse-cloth, the burd‘tha that gave him the nickname Baradaeus, so as to pass as a beggar; he covered twenty or thirty miles a day; he slept where he could;',
  'John of Ephesus says nothing of a disguise. James already wore the patchwork cloak as an ascetic during his fifteen years in Constantinople. When pursuers met him, John says, he sent them the wrong way. The distance is also too low.',
  JE18, '39564-39572; 39660-39670; 39480-39497', 'would pass the next night thirty or forty miles or more farther … if you set out, perhaps you will catch him',
  'He wore a patchwork cloak, the same poor clothing he had worn as an ascetic in the capital, and it gave him the nickname Baradaeus. He would finish his work in a place in a day and a night, John says, and be thirty or forty miles away by the next. When men hunting him met him on the road and asked for news of James, he sent them back the way he had come;',
  unc='Read in Brooks’s English, in a poor scan. The title’s “horse-blanket” comes from a later, spurious Life, which likens the cloak to a pack-saddle (PO 19, line 14547).')
C(Q, 'Pesilta, the fifteen years, the empress, the consecration by Theodosius, the numbers, the hunt', JE18, '39480-39760', 'Apart from the finding. PO 19, lines 10560-10720 and 14700-14706, also checked.')
C('syriac-orthodox-west-syriac-christianity#1', 'The counts in both works, the temple at Derira, Justinian’s money', 'john-of-ephesus_ecclesiastical-history-part3_paynesmith1860.txt', '8995-9010; 11920-11958', 'Lives, ch. 47: PO 18, lines 39038-39048. Shows a persecuted church persecuting. Strong.')
Q = 'the-church-of-the-east-under-persia#0'
F(Q, 'major', 'violence toned down and order changed',
  'In it sat a poorly dressed man whom Aba took for a Jew or a Christian; he ordered him out, and the man got out without a word.',
  'Aba hit him. The Life says he struck the student, threw his bag ashore and forced him out. He knew him by his dress for a consecrated Christian. The doubt whether he was a Jew or a Marcionite came later, on the bank, and led to the talk between them.',
  AB, '10714-10722', 'schlug er ihn, nahm die Tasche, die er bei sich hatte, warf sie ans Land und zwang ihn, aus- zusteigen. Der Student antwortete darauf kein Wort',
  'A student got in, and Aba knew by his clothes that he was a Christian. Aba struck him, threw his bag onto the bank and forced him out. The man got out without a word.')
F(Q, 'minor', 'order changed', 'Finally they sat together, and Aba asked who he was.',
  'The questions came on the bank, before the last crossing. After it Aba fell at the student’s feet and asked his pardon.',
  AB, '10741-10800', 'Da stieg er wieder in das Schiff'.replace('Da stieg er wieder', 'Wieder stieg er'),
  'On the bank Aba looked at him again and asked who he was.', sup='Lines 10785-10795: “fiel vor ihm nieder”.')
F(Q, 'major', 'wrong office and wrong order', 'He went to Nisibis, was baptized, studied there and at Edessa,',
  'The Life has him baptized in a village of his own country before he went to Nisibis. It also calls him not secretary to the governor of Beth Garmai but an official placed under the secretary of the finance director of Beth Aramaye.',
  AB, '10808-10850', 'trat er zur hei- ligen Taufe hinzu',
  'He was baptized in his own country, went to Nisibis to study, and taught there; he went on to Edessa,',
  unc='The opening should also read “an official under the finance director of Beth Aramaye”. Read in Braun’s German; the Syriac was not read.', sup='“Sekretär des Finanzdirektors dieses Gebietes von Bet Arämäje” (lines 10812-10816).')
C(Q, 'The squalls, Joseph called Moses, the travels, seven years in Azerbaijan, governing by letter', AB, '10670-10960; 11742-11830', 'Apart from the findings.')
C('the-church-of-the-east-under-persia#1', 'Gregory’s condemnation, Sabrisho’s choice, the three hundred, the twenty left, Barhadbshabba’s praise', 'chronicle-of-seert_histoire-nestorienne-seconde-partie-po13-ara-fra_scher1919.txt', '28596-28720', 'Barhadbshabba: PO 4, lines 21000-21014. Keeps the sources apart, with their disagreements. Strong.')
Q = 'armenian-christianity-after-avarayr#0'
F(Q, 'blocking', 'invented character and motive',
  'that a Persian officer, moved by what he saw, later told the Armenian hostages where it was',
  'No such officer exists. Both accounts name the man, Khoujig of Khuzistan, and both say he was already a Christian. In Elishe he is a soldier who believes in secret. In Lazar he is a Christian merchant who joins the party to save the relics. He did not tell the hostages where the graves were. He recovered the bones himself and brought them to the prisoners.',
  L2, '33111-33120; 34041-34066; 42088-42112', 'professait secrètement le chris- tianisme … ils les portèrent à l\'armée, et les tinrent cachés … fils de parents fidèles et pieux chrétiens',
  'that a man named Khoujig, a Christian who kept his faith hidden, went along with the executioners, recovered the bones and brought them to the Armenian prisoners',
  unc='Read in the French of Langlois’s collection, not in Armenian.')
C(Q, 'The names, the death order, the remote place, the guard on the bodies', L2, '32290-32330; 33085-33110; 33886-33990', 'Apart from the finding.')
Q = 'armenian-christianity-after-avarayr#1'
F(Q, 'major', 'misdescribes a source', 'Lazar’s version is drier and lets the political calculation show.',
  'Lazar is as hostile as Elishe. He calls Vasak “the perfidious Vasak”, “the impious Vasak”, “the traitor Vasak”. He gives him a different end: some years at court in misery, striking his own face with remorse.',
  L2, '40080-40100; 40683-40840; 41386-41420', 'vécut quelques années à la Porte, très-affligé et accablé de beaucoup de soufirances … il frappait son visage',
  'Lazar is no kinder: he calls him ‘the perfidious Vasak’ again and again. But he gives him a different end, some years at the Persian court, weeping and striking his own face with remorse.',
  unc='Read in French translation. The quotation “loved the world more than God” was looked for in Elishe’s chapters and not found; it needs a line reference or should lose its quotation marks.')
C(Q, 'The oath and the change of side, the hostages, the disgrace at court, the prison, the worms', L2, '28300-28320; 32040-32110; 32160-32200', 'Apart from the finding.')
M('chalcedonian-monasticism-judean-desert-and-gaza#1', 'not_held', note='The Life of Sabas is held only in a shortened Latin version that stops before the Origenist chapters (83-90).')
M('chalcedonian-monasticism-judean-desert-and-gaza#2', 'not_held', note='The letters of Barsanuphius and John were not found; the volume named for Dorotheus does not print them.')
C('early-benedictine-italian-monasticism#0', 'The request, the warning, the poison, the glass, the speech, the return', GG, '3640-3740', 'Gregory does not name the place; Vicovaro is later tradition.')
C('roman-church-gregorian#0', 'The seven processions, the eighty dead, the deacon as witness', GT, '20270-20330', 'Leaves out that Gregory tried to escape election. “And the poor” is not in Gregory of Tours’s list.')
C('roman-church-gregorian#1', 'The complaint, the image and cross, the order to restore, the answer to the zealots', NG, '1025-1066', 'Close throughout. Strong.')
C('roman-church-gregorian#2', 'The temples, the relics, the feasts, the steps', NG, '8198-8240', 'Close throughout.')
C('merovingian-gallic-christianity#0', 'People leaving after the Gospel; the doors', 'passiones-vitaeque-sanctorum-merovingici-mgh-srm-3-lat_krusch1896.txt', '35376-35384; 36923-36960', 'Only this scene was checked. The scan is broken at the key line. The habits listed from the sermons were not traced one by one.')
C('merovingian-gallic-christianity#1', 'The brother’s death, the bishop of Noyon, the nobles in church, the habit, her words', 'fredegar-liber-historiae-francorum-vitae-mgh-srm-2-lat_krusch1888.txt', '28113-28128; 28700-28710; 28796-28808', 'Apart from the finding. Baudonivia was not reread.')
Q = 'aksumite-christianity#1'
F(Q, 'major', 'credited to the wrong source', 'assembled a fleet — Procopius says Justin sent ships from Egypt — and crossed in 525',
  'Procopius says only that the king collected ships and an army, and he does not mention Justin. The ships from the ports of Roman Egypt and the Red Sea are in the Martyrdom of Arethas.',
  'procopius_wars-1-2-persian_dewing1914.txt', '2586-2596', 'He therefore collected a fleet of ships and an army and came against them',
  'assembled a fleet — the Martyrdom of Arethas lists merchant ships from the ports of Egypt and the Red Sea — and crossed in 525',
  sup='Martyrdom of Arethas, acta-sanctorum_octobris-tomus-10-lat_bruxelles1861.txt, lines 147918-147931.')
F(Q, 'minor', 'credited to the wrong source', 'vowing to become a monk afterwards, which Ethiopian tradition says he did, sending his crown to Jerusalem',
  'The Greek account itself tells how he became a monk and sent the crown.', 'acta-sanctorum_octobris-tomus-10-lat_bruxelles1861.txt', '149811-149836',
  'coronam regiam depo- neret et indueret vestem monasticam … obtulit Christo, eam mittens Hie- rosolymam', 'and says that afterwards he laid down his crown, sent it to Jerusalem and became a monk, as Ethiopian tradition also tells')
C(Q, 'The burned church and clergy, Ruhm, the conquest, the client king', 'book-of-the-himyarites-syr-eng_moberg1924.txt', '1852-1880; 3322-3336; 3446-3450', 'Apart from the findings. The letter of Simeon was not opened by itself.')
M('georgian-christianity#0', 'not_held', note='Iakob’s Martyrdom of Shushanik was not found in any language; the Georgian chronicle in Brosset only mentions her.')
Q = 'georgian-christianity#1'
F(Q, 'blocking', 'gets the quarrel wrong',
  'demanding that he condemn the council and depose a bishop, Movses of Tsurtavi, who had fled to Armenia complaining that Kyrion was introducing Chalcedonian usage into the very church where Shushanik was buried',
  'The Armenians did not want Movses deposed. He was their ally. Movses of Tsurtavi opposed Kyrion, was driven out and appealed to them. The man they told Kyrion to put out was another cleric, a “Khoujic” (a man from Khuzistan), whom they held to be a heretic.',
  UK, '28078-28092; 28628-28640', 'Enjoignez très sévèrement que personne ne l\'admette … je fus expulsé',
  'demanding that he condemn the council and put out a cleric from Khuzistan whom they called a heretic. They took the side of Movses, bishop of Tsurtavi, who had opposed Kyrion over the council, been driven out and fled to Armenia. His was the church where Shushanik was buried',
  unc='Read in Brosset’s French of Ukhtanes, a later Armenian historian who takes the Armenian side, in a poor scan. The Book of Letters itself was not found.')
F(Q, 'minor', 'one tone for several letters', 'and they are patient and unyielding',
  'The first reply is submissive: Kyrion thanks Movses “as my master” and says the Khoujic has already been sent away. The firmness comes later, after Abraham writes.',
  UK, '28199-28240; 28710-28745', 'nons sommes en tout', 'and they change: the first is humble and says he has done as he was told; the later ones do not give way')
C(Q, 'Letters from Movses and then Abraham; Kyrion’s appeal to the faith of Jerusalem; the breach', UK, '30685-30745', 'Apart from the findings.')
Q = 'byzantine-imperial-church-justinianic#1'
F(Q, 'minor', 'detail not in the entry', 'On the eve of the Nativity, humiliated in the service, he fell asleep in the church',
  'The Synaxarion entry has no humiliation. In the edition held, a footnote takes it from a later writer, Nikephoros Kallistos Xanthopoulos, who says Romanos had no ear for music and was mocked for it.',
  'nikodemos-hagiorite_synaxaristes-vol1-sep-feb-grc_1900.txt', '13996-14050', 'επάνω εις τόν άμβωνα',
  'On the night of the Nativity he fell asleep in the church. A later writer adds that he had no ear for music and that many mocked him for it. He', unc='Only Nikodemos’s modern retelling of the Synaxarion is held. The kontakia were not reread.')
C(Q, 'Emesa, Beirut, Anastasius, the Kyros church, the scroll, the ambo, the hymn', 'nikodemos-hagiorite_synaxaristes-vol1-sep-feb-grc_1900.txt', '13990-14055', 'Apart from the finding.')
M('church-of-caucasian-albania#0', 'uncertain', 'cic/texts/movses-daskhurantsi_beitraege-zur-albanischen-geschichte-deu_manandian1897.txt', 'Manandian’s study of the History, in German',
  'The Library has a study with extracts, not the History. It bears out the 628 invasion, the embassy to Shat with gifts, the submission and the famine (lines 561-600). The speech, the vestments, the twenty-five years as a hostage and the plague could not be checked.')
Q = 'nicene-visigothic-iberia#0'
F(Q, 'major', 'wrong ally', 'Hermenegild had rebelled against his father, and the Franks who might have helped him did not;',
  'Gregory of Tours blames the emperor’s army in Spain, which Leovigild bought off with thirty thousand gold pieces. After the killing the Frankish king Guntram was enraged and planned an army against Spain.',
  GT, '9998-10012; 16508-16513', 'The king gave thirty thousand pieces of gold to the imperial prefect to withdraw his help … King Guntram, enraged by these events, proposed to send an army into Spain',
  'Hermenegild had plotted against his father, which was wrong ‘even if he be a heretic’, and the emperor’s army, which should have helped him, had been bought off;',
  sup='The judgment on the plot: lines 13100-13107.')
F(Q, 'minor', 'source of the story changed', 'writing in Rome a decade later from what Leander had told him in Constantinople, makes him a martyr',
  'Gregory says he had it from many people who came from Spain. He names Leander as the man who converted Hermenegild and as his friend, not as his informant.',
  GG, '8012-8020', 'as I have learned of many which came from Spain', 'writing in Rome a decade later from what many travelers from Spain had told him, makes him a martyr')
C(Q, 'Ingund’s treatment, the refusal at Easter, the axe, the lights', GG, '8010-8070', 'Gregory of Tours: Dalton, lines 9945-10025. Apart from the findings.')
C('nicene-visigothic-iberia#1', 'Canon 57 clause by clause; the children; the later canons', 'mansi_sacrorum-conciliorum-collectio-tomus-10-lat_welter-facsimile1901.txt', '66044-66215', 'Two columns are mixed in the scan. “Tens of thousands” baptized under Sisebut was not traced to a source and needs one.')
Q = 'british-welsh-christianity#1'
F(Q, 'major', 'leaves out a killing from a list of crimes', 'He had put away his wife and murdered his nephew in order to marry the nephew’s widow.',
  'Gildas charges him with two murders here, of the nephew and of his own wife.',
  GI, '4995-5012', 'a double daring murder, the killing of the husband above named, and the wife that was for a time regarded by thee as thine',
  'He had murdered his nephew, and his own wife as well, in order to marry the nephew’s widow.')
F(Q, 'minor', 'order of events', 'and had left it again, ‘like a dog returning to its vomit’, to seize the throne',
  'He was already king. Gildas says the vow came after his reign had turned out as he wished.', GI, '4868-4915', 'When the dream of thy oppressive reign turned out according 5 to thy wish',
  'and had left it again, ‘like a sick dog’ going back to its vomit, for his old life as king')
C(Q, 'The dragon, the uncle, the vow, the flatterers, the teacher, the call to repent', GI, '4756-5000; 5136-5145', 'Apart from the findings.')
