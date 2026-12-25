"""The sentences W4 left unchecked in its thirteen partly verified stories."""
from common import F, C, M
SO = 'npnf202_socrates-sozomen-ecclesiastical-histories.xml'
C('persian-church-of-the-east-early#0', 'Every sentence on Symeon and Usthazanes', SO, '28870-28995', 'W4 checked most; the rest holds.')
C('persian-church-of-the-east-early#1', 'The three women, the sickness, the charge, the offer, the poles', SO, '29068-29102', 'W4 checked most; the rest holds. Sozomen says ‘one of the Magi’, not a judge. Strong on the charge against the Jews.')
C('jerusalem-liturgical-pilgrimage-christianity#1', 'Her birth and widowhood, the exiles, the arrest, the speech, the apology, the monastery', 'palladius_lausiac-history_clarke1918.txt', '497-512', 'Close. It leaves out that the consular put her in prison, and that she carried the monks their food by night in a slave’s dress.')
Q = 'pneumatomachian-current#0'
F(Q, 'major', 'outcome reversed', 'the emperor sent Eunomius, the Anomoean, to take the see, and the city would not receive him',
  'Socrates and Sozomen both say that Eunomius took the see. He came with an imperial edict, expelled Eleusius and took over the churches, and the people who stood by Eleusius built their own church outside the walls.',
  SO, '12455-12460; 37856-37864', 'after erecting a sacred edifice without the city',
  'Eunomius, the Anomoean, came with an order from the emperor, drove Eleusius out and took the churches. The people who stood by Eleusius built a church of their own outside the walls')
C(Q, 'The threat, the signing, the return, the plea, the refusal', SO, '12420-12445; 37843-37855; 15090-15110', 'Apart from the finding. On W4’s editorial note: Sozomen (37849-37852) does give the sense of the long quotation, that he could not serve as priest after being a traitor to his own doctrine. It should be a paraphrase, not a quotation.')
Q = 'aquileian-christianity#0'
F(Q, 'major', 'invented circumstances', 'in a house crowded with fugitives, without proper books, at the urging of his patron Ursacius, who wanted the whole of Origen on the Pentateuch in Latin before either of them died',
  'The preface has no crowded house, no lack of books and no word about dying first. It speaks of fear, of quiet nights when he could work, of Ursacius finding the secretary too slow, and of his own failing eyes. It was Rufinus who had promised to translate all of Origen on the Law. Nothing in it makes Ursacius a patron; Rufinus calls him brother.',
  'npnf203_theodoret-jerome-gennadius-rufinus.xml', '58978-59015', 'when there was a quiet night, and our minds were relieved from the fear of an attack',
  'on the quiet nights when they did not fear an attack, with his eyesight failing. A friend named Ursacius urged him on, and thought the secretary wrote too slowly. Rufinus was keeping a promise to put all of Origen’s work on the Law of Moses into Latin')
C(Q, 'The flight, Pinianus’s household, Reggio burning across the strait, Jerome’s scorpion and hydra', 'npnf203_theodoret-jerome-gennadius-rufinus.xml', '44399-44452; 58969-59015', 'Apart from the finding.')
PA = 'patrick_writings-and-life-with-muirchu-eng_white1920.txt'
Q = 'insular-irish-monastic-christianity#0'
F(Q, 'blocking', 'source reversed', 'whom Patrick identifies as fellow Christians and fellow Romans',
  'Patrick says the opposite. He refuses to call them his own fellow citizens, or fellow citizens of the holy Romans. They are fellow citizens of demons.',
  PA, '2856-2862', 'fellow-citizens of demons because of their evil deeds',
  'whom Patrick will not call fellow citizens of his own, or of the holy Romans, but only ‘fellow-citizens of demons’', unc='His words imply that they claimed to be both. The page may say so if it is marked as an inference.')
F(Q, 'major', 'birth reversed', 'He defends himself against the charge, which he plainly expects, that a man of low birth and poor Latin has no standing to judge a king',
  'In the Letter Patrick says he was freeborn, the son of a decurion, and that he sold his noble rank for the good of others.',
  PA, '2989-2992', 'I was freeborn according to the flesh',
  'He defends his right to speak. He was freeborn, he says, a decurion’s son, and he sold his noble rank for the good of others')
C(Q, 'The chrism, the killing, the captives, the priest, the jeering, the ban on food and alms, the sale to the Picts', PA, '2850-3150', 'Apart from the findings. The text names those begged for as captives and ‘baptized damsels’; it does not mention boys. ‘In Ireland’ is said to be despised by the raiders, which would be a better point than low birth.')
JO = 'jonas-bobbio_life-of-st-columban_munro1895.txt'
Q = 'insular-irish-monastic-christianity#1'
F(Q, 'major', 'the king’s apology left out', 'and rebuked Theuderic for his concubines. The king came to Luxeuil',
  'Jonas says that after the dishes broke the king and his grandmother hurried to Columbanus the next morning, asked him to forgive them and promised to change. They broke the promise, and he then sent the letter that threatened to put the king out of communion.',
  JO, '946-954', 'Both begged him to forgive their past sins and promised amendment',
  'The next morning the king and Brunhild begged his forgiveness and promised to change. They did not, and he wrote threatening to cut the king off from communion. The king came to Luxeuil')
F(Q, 'minor', 'who came to whom', 'sent for him', 'Jonas says Columbanus happened to go to her.', JO, '906-908', 'happened one day to go to Brunhilda', 'received him at her villa')
C(Q, 'The refusal to bless, Brunhild’s motive, the ban, Époisses, the broken dishes, the barred rooms, the reply about martyrdom', JO, '890-1010', 'Apart from the findings.')
JE = 'john-ephesus_ecclesiastical-history-part3_paynesmith1860.txt'
Q = 'nubian-christianity#0'
F(Q, 'major', 'words added inside a quotation', '‘used to say that from the third to the tenth hour he sat in caves full of water, naked except for a linen garment, and taught the people from there’, and that the only way to bear it was to keep still',
  'John says Julian took refuge in the caves from the heat. He does not say that he taught from them, or that he kept still: if he left the water, his skin blistered. That he endured it and taught the people is a separate sentence. The title, ‘Julian Preaches from a Cave Full of Water’, rests on the added words.',
  JE, '11093-11103', 'And if he left the water his skin, he said, was blistered by the heat',
  '‘used to say that from nine o’clock until four in the afternoon he was obliged to take refuge in caverns, full of water’, where he sat in a linen garment. If he left the water, he said, the heat blistered his skin', sup='Payne Smith’s translation; the Syriac was not checked.')
F(Q, 'major', 'an open hearing that was not one', 'The Nobadian king received Julian, heard both cases, and, having been told that the emperor’s own wife had sent the first party, chose the Miaphysite faith and sent the imperial envoy home.',
  'The king accepted Julian’s faith before the emperor’s envoy came, because the governor of the border had held the envoy back for fear of Theodora. Julian told the king what answer to give, and the king gave it.',
  JE, '10990-11085', 'and what answer they should give',
  'Theodora had the emperor’s envoy held up at the border, so Julian arrived first. The Nobadian king accepted his faith, and Julian told him what to say when the envoy came. The king kept the emperor’s gift and sent the envoy home.')
C(Q, 'The two missions, the robes, the two years, the baptisms, the bishop left in charge', JE, '10985-11125', 'Apart from the findings.')
C('gothic-and-vandal-homoian-christianity#0', 'The flight, the threats, the house, the order, the tongues and hands, the later speech', 'mgh-aa-3_victor-vitensis-corippus-halm1879.txt', '4058-4080', 'Holds. Procopius adds that two of them later lost their speech, which the story leaves out.')
BE = 'bede_ecclesiastical-history-english-people_giles1903.txt'
Q = 'british-welsh-christianity#0'
F(Q, 'major', 'the ending left out', 'Augustine, seated, did not rise. Read from the other side, it is the record of a conquered people’s church declining to evangelize its conquerors, told by the conquerors’ historian, who kept the hermit’s test and the unrisen chair in the story anyway.',
  'Bede goes on. The Britons refused, and Augustine is said to have threatened that they would die at English hands. Later the pagan king Ethelfrid killed about twelve hundred of the monks of Bangor as they prayed, and Bede calls it God’s judgment on them. The story names those monks and does not say what happened to them.',
  BE, '3666-3690; 3712-3724', 'hundred of those that came to pray are said to have been killed',
  'Augustine, seated, did not rise, and the Britons refused him. Bede says he warned them that they would die at English hands. Years later the pagan king Ethelfrid had about twelve hundred of the monks of Bangor killed as they prayed. Bede calls it the judgment of God. Yet he, the conquerors’ historian, kept the hermit’s test and the unrisen chair in the story.')
C(Q, 'The oak, the demands, the blind man, the second meeting, the seven bishops, the monks’ labor, the hermit’s words', BE, '3565-3700', 'Apart from the finding.')
RU = 'russian-primary-chronicle_cross1930.txt'
Q = 'kievan-rus-christianity#0'
F(Q, 'minor', 'how he died', 'The killers came at dawn, thrust spears through the tent, and killed him and his servant George', 'The chronicle gives no hour. Boris was still breathing when they carried him off, and Sviatopolk sent two Varangians, one of whom put a sword through his heart.',
  RU, '11140-11147', 'two Varangians to finish him', 'The killers broke into the tent with spears. They wounded him to death, and two of Sviatopolk’s men finished it with a sword. They also killed his servant George')
C(Q, 'The return, the refusal, the psalms, George and the gold torque, Gleb’s summons, the warning, the cook', RU, '11062-11215', 'Apart from the finding. Only the chronicle was read, not the separate Lives.')
ME = 'mechthild_fliessende-licht-der-gottheit-gmh_morel1869.txt'
Q = 'the-beguines#1'
F(Q, 'major', 'reason changed', 'and that he had chosen ‘an unlearned mouth’ precisely because the learned would not have listened to their own kind',
  'The text gives another reason. God’s grace runs downhill, like water, to the lowest and smallest place, and it honors him that an unlearned mouth should teach learned tongues.',
  ME, '4975-5002', 'De der vngelerte munt Die gelerte zungen',
  'and that his grace, like water, runs down to the lowest place, so that ‘the unlearned mouth’ now teaches the learned tongues', unc='Middle High German, read without a modern translation.')
C(Q, 'The warning, the prayer, the book held in God’s hand, the truth no one can burn, the stinking goats', ME, '4931-5002; 11690-11700', 'Apart from the finding and W4’s editorial note.')
C('joachimite-current#0', 'Hugh of Digne at Hyères in 1248, the shock of 1250, the words after 1260', 'salimbene_from-st-francis-to-dante_coulton1907.txt', '7868-7900; 8034-8062', 'Apart from the finding, holds so far as Coulton’s English extracts go. The place and cause of Frederick’s death were not found there.')
