"""The five stories labelled 'checked directly against the primary text' that W4 had corrected: what its corrections did not cover."""
from common import F, C, M, FIND
N = len(FIND)
SO = 'npnf202_socrates-sozomen-ecclesiastical-histories.xml'
AX = 'auxentius-durostorum_epistula-de-fide-vita-obitu-wulfilae_kauffmann1899.txt'
G = 'npnf205_gregory-nyssa-dogmatic-treatises.txt'
Q = 'gallic-nicene-episcopate#0'
F(Q, 'minor', 'the delegates’ surrender left out', 'the emperor refused to receive their delegates', 'Sulpicius, the source the story follows, says the emperor saw the ten delegates and forced them to join in communion with the other side. When they came back, their own party refused them communion.',
  'npnf211_sulpitius-severus-vincent-lerins-cassian.xml', '11285-11312', 'when the deputies returned, they were refused communion', 'the emperor pressed their delegates into communion with the other side', unc='Other accounts, not reread here, have him put the delegates off.')
C(Q, 'The provisions, the refusal, the three Britons, the wearing down through the winter', 'npnf211_sulpitius-severus-vincent-lerins-cassian.xml', '11192-11235; 11285-11345', 'Apart from the findings here and in W4. The council of Paris and Jerome’s sentence were not reread.')
Q = 'homoian-arian-christianity#0'
F(Q, 'minor', 'words given to the wrong witness', 'Philostorgius, the Arian historian who is the main source, calls him ‘the impious’', 'Philostorgius’s chapter gives the ruler no such name. It is Auxentius, Ulfila’s pupil, who calls him irreligious, sacrilegious and tyrannical. The seven years are his too.',
  AX, '7173-7176', 'iudice gothorum tyrannico', 'Ulfila’s pupil Auxentius calls him ‘irreligious and sacrilegious’')
C(Q, 'Captive forebears, Eusebius, the seven years, Constantius and the crossing, thirty-three years in Roman land, the books of Kings, the Moses of his day', AX, '7173-7290', 'Apart from the findings here and in W4. Philostorgius II.5 is at line 120 of the Walford translation. Auxentius compares Ulfila with Moses as well.')
Q = 'anomoean-eunomian-christianity#0'
F(Q, 'major', 'quotations not found, and birth', 'a slave’s son, a vine-dresser, a tinker who took up medicine to make money, who ‘turned to the study of Aristotle’ and practiced disputation ‘like the gladiators’',
  'Neither quoted phrase is in the chapter cited, Against Eunomius I.6. Gregory calls Aetius himself a serf who had escaped from a vineyard. He also tells of a cheat: Aetius was punished for swapping a woman’s gold trinket for a gilded one.',
  G, '3294-3345', 'serfdom in the vineyard to which he belonged',
  'a runaway serf from a vineyard, a tinker punished for swapping a woman’s gold trinket for a gilded one, a quack’s assistant, who argued from what he remembered of Aristotle', sup='The whole volume was also searched for “gladiator”; the one hit is a comparison elsewhere.')
F(Q, 'minor', 'birthplace', 'says he was born poor at Antioch, lost his father young', 'Philostorgius says he came from Coele-Syria. His father, an army supply officer, died in debt, and the governor took what was left.',
  'philostorgius_ecclesiastical-history_walford1855.txt', '178', 'He says that Aetius', 'says he came from Coele-Syria and was left destitute when his father, an army supply officer, died in debt')
C(Q, 'The goldsmith, the mother, the teachers, Sopolis, the night work', 'philostorgius_ecclesiastical-history_walford1855.txt', '178-182', 'Apart from the findings here and in W4.')
C('apollinarian-christianity#0', 'Father and son, the dialogues, the law’s short life, Socrates’s verdict', SO, '11222-11262; 36675-36712', 'Apart from W4’s two findings, nothing more was found.')
Q = 'apollinarian-christianity#1'
F(Q, 'minor', 'the restoration put last', 'The two were eventually restored and Apollinaris the younger became bishop', 'It was Theodotus who took the two back, before George’s time. Sozomen says George would not relent. With W4’s correction in place this sentence would contradict it.',
  SO, '39070-39086', 'besought him repeatedly to restore him to communion', 'Apollinaris the younger later became bishop')
C(Q, 'The friendship, Theodotus’s fear, George’s attempt, the two explanations', SO, '9928-9965; 39050-39095', 'Apart from the findings here and in W4.')
for f in FIND[N:]: f['late'] = 1  # numbered last, so earlier ids stay as they were at df954cac
