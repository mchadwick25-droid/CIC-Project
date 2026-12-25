from common import F, C, M
EH = 'npnf201_eusebius-church-history-life-of-constantine.xml'
CY = 'anf05_hippolytus-cyprian-caius-novatian.xml'
SO = 'npnf202_socrates-sozomen-ecclesiastical-histories.xml'
T3 = 'anf03_tertullian.xml'
C('post-apostolic-house-church#0', 'Every sentence of the hearing, the land and its worth, the hands, the kingdom, the release, Trajan', EH, '16845-16940; 19370-19390', 'Keeps Eusebius’s words apart from Hegesippus’s.')
C('post-apostolic-house-church#1', 'The Greek hearing sentence by sentence, the stake, Agathonice', 'acta-martyrum-selecta_gebhardt1902.txt', '1080-1282', 'Greek read in a poor scan. The Latin account was not reread.')
C('post-apostolic-house-church#2', 'Every episode, in order', EH, '26870-27620', 'Close throughout.')
C('post-apostolic-house-church#3', 'The hearing, every answer, the sentence', 'perpetua-scillitan-martyrs-lat-grc_robinson1891.txt', '7372-7549', 'The closing notes on Augustine and the Greek version were not rechecked.')
M('post-apostolic-house-church#4', 'uncertain', note='held as a blind review; not opened')
C('greek-apologists-second-century#0', 'The whole examination, the names, the bath, the sentence', 'anf01_apostolic-fathers-justin-irenaeus.xml', '29264-29384')
C('greek-apologists-second-century#1', 'The marriage, the divorce, the petition, Ptolemaeus, Lucius, the third man', 'anf01_apostolic-fathers-justin-irenaeus.xml', '16765-16840')
C('latin-apologists#0', 'Date, search, burning of the books, the argument, the Guards, the edict, the man who tore it', 'anf07_lactantius-apostolic-constitutions-didache-liturgies.xml', '10152-10176', 'Eusebius VIII.5 (npnf201, lines 43828-43845) also checked.')
C('apocryphal-and-pseudepigraphal-literature#0', 'Visit, first ruling, second reading, the quotations', EH, '33690-33800', '“Small” church is not in Eusebius; editorial only.')
C('apocryphal-and-pseudepigraphal-literature#1', 'Tertullian’s notice, his argument', T3, '57770-57795', 'The Egeria and Jerome sentences were not rechecked.')
C('alexandria-catechetical#0', 'Every event and all three quotations against the English', EH, '32893-33006')
C('latin-pastoral-congregational-christianity#0', 'The Roman letter and its quotations, Cyprian’s own rule', CY, '28798-28822; 29115-29122')
F('latin-pastoral-congregational-christianity#1', 'minor', 'credited to the wrong writer',
  'the crowd, by Pontius’ account, cried out to be killed with him',
  'The cry is in the court record, the Acta. Pontius says only that the whole congregation wished to suffer with him.',
  'ruinart_acta-martyrum-sincera-lat-grc_ratisbon1859.txt', '28195-28202', 'Et nos cum ipso decollemur',
  'the crowd, by the account in the Acta, cried out, ‘Let us be beheaded with him’', sup='Pontius, ch. 18: anf05, lines 28262-28276.')
C('latin-pastoral-congregational-christianity#1', 'The gardens, the rumor, the night watch, the friends inside', CY, '28160-28232', 'Apart from the finding.')
C('latin-pastoral-congregational-christianity#2', 'The psalms on the wall, the tears, the closed door, repentance, no will, the library', 'possidius_vita-augustini_weiskotten1919.txt', '4065-4085; 4915-4990')
C('tertullian-s-voice#0', 'The whole scene and all the quotations', T3, '7687-7740')
C('tertullian-s-voice#1', 'Arrius Antoninus, the reply, the warning to Scapula', T3, '8877-8900')
F('marcion-marcionism#0', 'major', 'miscount that leaves out the best evidence',
  'twice notes something his sources could have left out',
  'Eusebius does it three times. The third is the closest match to this story’s title: Asclepius, called a bishop of Marcion’s sect, burned at Caesarea on the same pyre as the ascetic Peter Apselamus, in Eusebius’s own lifetime.',
  EH, '47043-47059', 'A certain Asclepius … a bishop of the sect of Marcion, possessed as he thought with zeal for religion, but “not according to knowledge,” … ended his life on one and the same funeral pyre.',
  'three times notes something he could have left out. In his own lifetime, he says, Asclepius, a bishop of Marcion’s sect, was burned at Caesarea on the same pyre as the ascetic Peter Apselamus',
  sup='The two notices the story does tell are right: lines 23678-23681 and 40472-40474.')
F('manichaeism#0', 'minor', 'scene changed',
  'and when he got him alone with the questions, Faustus declined to pretend',
  'Augustine was not alone with him. He says he raised the questions together with his friends.',
  'npnf101_augustine-confessions-letters.xml', '7908-7925', 'When I might speak, and began, in conjunction with my friends, to engage his attention',
  'and when he and his friends at last put the questions to him, Faustus declined to pretend')
F('manichaeism#0', 'minor', 'action given to the wrong person',
  'Faustus, discovering Augustine’s literary training, asked to read the Latin authors with him instead',
  'Augustine says he himself began the reading. Some of the books were Faustus’s wish and some were Augustine’s choice.',
  'npnf101_augustine-confessions-letters.xml', '8012-8024', 'I began to occupy myself with him in the study of that literature which he also much affected … and in reading with him either what he expressed a wish to hear, or I deemed suited to his bent of mind.',
  'Augustine then began to read literature with him instead, partly what Faustus asked for and partly what he thought would suit him')
F('montanism-the-new-prophecy#0', 'minor', 'detail not in the source',
  'and elders who tested every word before receiving it',
  'Tertullian says she reported “to us” and that everything was examined with care. He does not say who did it.',
  T3, '15814-15822', 'she is in the regular habit of reporting to us whatever things she may have seen in vision (for all her communications are examined with the most scrupulous care',
  'and people who tested every word before receiving it')
F('montanism-the-new-prophecy#1', 'minor', 'words in quotation marks are not the source’s',
  'They were prevented — ‘hindered by those who were with her’, Themiso and the others —',
  'The writer’s own words are stronger, and the quoted ones are not his. Eusebius says “others who plainly co-operated with the spirit” stopped them; the writer says Themiso’s followers “muzzled” the bishops.',
  EH, '29790-29900', 'whose mouths the followers of Themiso muzzled, refusing to permit the false and seductive spirit to be refuted by them',
  'They were prevented: Themiso’s followers, the writer says, ‘muzzled’ their mouths')
F('novatianism#0', 'blocking', 'invented quotation',
  'Their own short letter to Cyprian survives too, admitting that ‘we were ignorant’ of what Novatian intended and thanking him for his persistence.',
  'The letter says neither. It is a few lines long: they have taken advice, passed over everything else for the sake of peace, and made peace with Cornelius. There is no admission of ignorance and no thanks.',
  CY, '33285-33306', 'considering the interests and the peace of the Church, having passed by all other matters, and reserved them to God’s judgment, have made peace with Cornelius our bishop, as well as with the whole clergy',
  'Their own short letter to Cyprian survives too. It admits nothing. For the good and the peace of the church, they write, they have passed over all other matters, left them to God’s judgment, and made peace with ‘Cornelius our bishop’.')
F('novatianism#0', 'major', 'words in quotation marks are not theirs',
  'said that they had been ‘circumvented by crafty and deceitful words’, that they had not understood what they were joining, and asked to be received',
  'Cornelius quotes their confession, and these are not the words. What they said they had not known was what stood in the letters sent out in their names.',
  CY, '32975-33030', 'We confess our error; we have suffered imposture; we were deceived by captious perfidy and loquacity.',
  'said they had not known what was in the letters sent out in their names, and confessed: ‘We confess our error; we have suffered imposture; we were deceived by captious perfidy and loquacity’')
F('novatianism#1', 'major', 'invented detail about a witness',
  'Socrates adds that he had it from an old peasant who had fought that day as a young man.',
  'Socrates says neither that the man was old nor that he fought as a young man. He says a peasant told him he was present, and that many others from the province told him the same.',
  SO, '9112-9118', 'I learnt these things from a Paphlagonian peasant who said that he was present at the engagement; and many others of that province corroborate this account.',
  'Socrates adds that he had it from a Paphlagonian peasant who said he had been there, and that many others from the province told him the same.')
F('novatianism#1', 'major', 'quotation not in the source',
  'The Novatianists there ‘were peasants and rustics’. Socrates says they armed themselves',
  'Neither Socrates nor Sozomen says this in the passage. Sozomen says Macedonius expected people “unaccustomed to arms” to be terrified.',
  SO, '34208-34216', 'For he imagined that men who are unaccustomed to arms would, on the first appearance of soldiers, be seized with terror',
  'Macedonius expected, Sozomen says, that people not used to weapons would take fright at the first sight of soldiers. Instead, Socrates says, they armed themselves')
F('anatolian-church-third-century#0', 'blocking', 'reverses its source',
  'Women taken captive and raped were not to be treated as defiled unless their earlier life gave reason to think they had consented — and Gregory is uneasy even about that qualification.',
  'Gregory shows no unease about it. He presses it: a woman whose earlier life was suspect should not readily be admitted to common prayer.',
  'anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml', '2017-2036', 'the habit of fornication evidently becomes an object of suspicion also in the time of captivity. And one ought not readily to have communion with such women in prayers.',
  'Women who had lived chastely and were raped in captivity had not sinned, he wrote, and he quoted Deuteronomy: ‘there is in the damsel no sin worthy of death’. But a woman whose earlier life was suspect stayed under suspicion, and should not readily be admitted to common prayer.')
F('anatolian-church-third-century#0', 'major', 'invented quotation and detail',
  'Some, ‘what is most grievous of all’, had seized their own neighbors who escaped from the enemy and held them for ransom.',
  'The quoted words are not in the letter and no ransom is mentioned. Gregory had only heard a report, which he calls “surely incredible”, that some were holding escaped captives by force.',
  'anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml', '2144-2158', 'some have gone to such a pitch of cruelty and inhumanity, as to be detaining by force certain captives who have made their escape',
  'Some, it was reported to him, were holding by force captives who had escaped from the enemy. He called the report ‘surely incredible’ and wanted commissioners sent to look into it.')
F('anatolian-church-third-century#0', 'major', 'later addition treated as the author’s',
  'For these Gregory prescribes the graded penance the letter is famous for — weeping outside the church door, hearing, kneeling, standing.',
  'The steps are spelled out only in the eleventh canon, which the edition in the Library says is not genuine. For the captors, Gregory asks for commissioners, not a penance. For the greedy he orders excommunication, so the closing line about “repentance rather than expulsion” is also too smooth.',
  'anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml', '2222-2256', 'This is a genuine epistle, all but the eleventh canon.',
  'Those who made a profit out of the disaster were to be put out of the church. Those who owned up and gave things back were placed among the penitents, or restored to prayer. The famous list of steps, weeping outside the door, hearing, kneeling, standing, was added to the letter later.',
  unc='That the eleventh canon is a later addition is the editor’s judgment in this edition, and the usual one.', sup='Canon II, lines 2040-2080: “it seemed good to excommunicate such persons”. Canons VIII and IX, lines 2182-2208.')
C('antiochene-church-third-century#0', 'Eusebius’s two notices; the Eucharist on his own chest', EH, '44729-44736; 48000-48020', 'The Eucharist story is in Philostorgius II.13 (Walford, line 136). Chrysostom’s homily was not found in the Library; that sentence was not checked.')
F('palestinian-church-pre-constantinian#1', 'major', 'misstates one side of an argument',
  'Origen answered with a long letter that concedes the puns are Greek and argues everything else',
  'He does not concede it. He says he had asked several Jews, who could not tell him, and that he is still in doubt. He adds that the translators may have found Greek words to match a Hebrew play on words.',
  'anf04_tertullian4-minucius-felix-commodian-origen1-2.xml', '35294-35320', 'On this point, however, I am still in doubt … I am cautious of affirming whether or not there is any correspondence to this play of words in the Hebrew.',
  'Origen answered with a long letter that gives way on nothing. On the puns he says he is ‘still in doubt’, since the Jews he asked could not tell him the Hebrew words. For the rest, he argues', sup='Section 12, lines 35568-35596.')
F('palestinian-church-pre-constantinian#1', 'minor', 'words in quotation marks are not the source’s',
  'and that ‘we are not to reject what is read in the churches’ because a Hebrew copy lacks it',
  'The sentence is not in the letter. Origen makes the point by irony.',
  'anf04_tertullian4-minucius-felix-commodian-origen1-2.xml', '35244-35252', 'we are forthwith to reject as spurious the copies in use in our Churches, and enjoin the brotherhood to put away the sacred books current among them',
  'and asking with irony whether Christians are now ‘to reject as spurious the copies in use in our Churches’ because a Hebrew copy lacks a passage')
C('roman-church-third-century#0', 'The bank, the flight, the treadmill, the synagogue, the mines, the release, the rules as bishop', CY, '13661-13920', 'Keeps saying whose account it is. Strong.')
C('roman-church-third-century#1', 'Cyprian’s letter: the messengers, the terms, the sentence on Xistus, the close', CY, '41143-41202', 'Damasus and Ambrose were not rechecked.')
C('bardaisanite-current#0', 'The visit, Avida’s question, his shyness, the reply, the peoples and the Christians', 'anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml', '67905-67990; 68930-69000')
