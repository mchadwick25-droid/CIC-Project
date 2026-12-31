from briefvideo import *

SERIES = 'Perpetua'
AUDIO = 'Sandbox/Brief-Videos/episodes/perpetua/audio/perpetua.mp3'
DURATION = 533.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(-2, 36, 28, 47, 12600)
CITY.update({'Rome': (12.5, 41.9), 'Carthage': (10.33, 36.85)})
NOW = {'Rome': 'Italy', 'Carthage': 'by Tunis, Tunisia'}
DARK = (26, 24, 22)


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


ACCOUNT = 'Perpetua’s account in Latin · printed in Paris, 1689'
LADDER = 'A man at the foot of a ladder · damaged catacomb painting, Rome · 4th century · color copy, 1903'
GARDEN = 'A shepherd milking, and a woman at prayer · catacomb painting, Rome · late 3rd century · color copy, 1903'
FATHER = 'A Roman of those years, his name lost · marble · 200–225'
CHILD = 'A child of Roman times, name lost · marble · 150–200'
SEVERUS = 'The emperor Septimius Severus and his family at a sacrifice · Lepcis Magna, Libya · early 3rd century'

timeline([
    (0.0, OPENING(IMG('jug.jpg', '', key='jug-title'), 'Perpetua', 'Carthage, in Roman North Africa, about the year 203')),
    (4.4, IMG('jug.jpg', 'Clay jug · Roman · 1st century', key='jug')),
    (8.45, CARD('Nor can I call myself anything but what I am: a Christian.', 'Perpetua, to her father', width=1000)),
    (13.0, IMG('bearded-man.jpg', FATHER, fit=(1.0, 1.08, 0.5))),
    (28.0, IMG('villas.jpg', 'Remains of Roman houses, Carthage · modern photograph', key='villas')),
    (32.2, IMG('roman-woman.jpg', 'A Roman woman of those years, her name lost · marble · 193–211', fit=(1.0, 1.08, 0.4))),
    (39.7, PLACES(['Carthage', 'Rome'], (((12.5, 38.0), 22), ((11.4, 37.0), 13)), label_at={'Carthage': 0.4, 'Rome': 0.4}, now=NOW,
                  notes=[('Mediterranean Sea', (15.4, 35.2)), ('Roman North Africa', (8.4, 35.3))])),
    (47.1, IMG('maids.jpg', 'A maid at work, her name lost · mosaic from Carthage · 4th century', key='maid')),
    (51.6, IMG('account-opening.jpg', ACCOUNT, key='account-names')),
    (59.4, IMG('makthar-church.jpg', 'A later church of Roman North Africa · Makthar, Tunisia · modern photograph', key='church')),
    (65.1, IMG('zaghouan.jpg', 'The spring that fed Carthage’s aqueduct · Zaghouan, Tunisia · 2nd century', key='zaghouan')),
    (74.2, IMG('el-jem-under.jpg', 'Beneath the amphitheater at El Jem, Tunisia · 3rd century', key='under')),
    (76.2, CARD('I was terrified, because I had never known such darkness.', 'Perpetua', width=1000)),
    (82.0, IMG('clay-lamp.jpg', 'Clay lamp · Roman · about 90–140', fit=(0.92, 1.0, 0.4))),
    (86.8, IMG('child.jpg', CHILD, fit=(1.0, 1.08, 0.4))),
    (95.6, CARD('Suddenly the prison became a palace to me, and I would rather have been there than anywhere else.', 'Perpetua')),
    (102.2, IMG('account-vision.jpg', '“Then my brother said to me…” · ' + ACCOUNT, key='brother')),
    (108.3, IMG('ladder.jpg', LADDER, key='ladder')),
    (112.6, IMG('serpent.jpg', 'A painted serpent · Ostia, the port of Rome', key='serpent')),
    (115.7, NAME([('Saturus', 1.0)], sub='their teacher')),
    (121.4, CARD('Perpetua, I am waiting for you.', 'Saturus, in her vision', width=1000)),
    (125.2, IMG('snake.jpg', 'Bronze snake · Roman', key='snake')),
    (133.0, IMG('milking.jpg', GARDEN, key='shepherd')),
    (141.0, CARD('Welcome, child.', 'The shepherd, in her vision')),
    (143.9, IMG('milking.jpg', GARDEN, key='garden')),
    (149.0, IMG('milking.jpg', GARDEN, key='prayer')),
    (156.7, IMG('old-man.jpg', 'An elderly Roman, his name lost · marble · 2nd century', fit=(1.0, 1.08, 0.4))),
    (161.0, CARD('Daughter, have pity on my white hair.', 'Her father', width=1000)),
    (164.9, IMG('child.jpg', CHILD, key='child')),
    (171.3, CARD('Do not destroy us all. If you suffer, none of us will speak freely again.', 'Her father', width=1100)),
    (177.4, IMG('old-man.jpg', 'An elderly Roman, his name lost · marble · 2nd century', key='old-man')),
    (184.8, IMG('roman-woman.jpg', 'A Roman woman of those years, her name lost · marble · 193–211', key='woman')),
    (192.3, CARD('We are not in our own power, but in God’s.', 'Perpetua, to her father', width=1000)),
    (197.2, IMG('severus-sacrifice.jpg', SEVERUS, key='sacrifice')),
    (204.0, IMG('tertullian.jpg', 'Tertullian, on praying for the emperors · his Apology, printed in 1513', key='tertullian')),
    (214.8, IMG('altar.jpg', 'A sacrifice at an altar · from the arch of Septimius Severus, Lepcis Magna, Libya', key='altar')),
    (224.0, IMG('forum-1.jpg', 'Remains of the Roman forum, Carthage · modern photograph', key='forum-1')),
    (228.7, IMG('forum-2.jpg', 'Remains of the Roman forum, Carthage · modern photograph', key='forum-2')),
    (234.8, CARD('Have pity on the baby.', 'Her father')),
    (237.7, CARD('Spare your father’s white hair. Spare your little boy. Offer the sacrifice for the safety of the emperors.', 'The acting governor')),
    (246.3, NAME([('“I will not.”', 0), ('“Are you a Christian?”', 2.3), ('“I am a Christian.”', 3.9)])),
    (252.6, IMG('bearded-man.jpg', FATHER, key='bearded')),
    (258.0, CARD('I grieved for my father as if I had been struck myself.', 'Perpetua', width=1000)),
    (263.6, IMG('amphitheater-1.jpg', 'The amphitheater, Carthage · modern photograph', key='amphitheater-1')),
    (270.0, IMG('bottle.jpg', 'Glass bottle with a spout · Roman · late 2nd–4th century', fit=(1.0, 1.08, 0.4))),
    (276.1, IMG('tunic.jpg', 'A child’s tunic · Egypt · 4th–7th century', key='tunic')),
    (285.7, IMG('child.jpg', CHILD, key='child-2')),
    (288.3, IMG('boy-bird.jpg', 'A boy with a bird, his name lost · painted cloth, Egypt · 150–250', fit=(1.0, 1.08, 0.4))),
    (297.6, IMG('el-jem-under.jpg', 'Beneath the amphitheater at El Jem, Tunisia · 3rd century', key='dark')),
    (303.3, IMG('basin.jpg', 'Stone basin · Roman · 2nd–3rd century', key='basin')),
    (310.3, IMG('milking.jpg', 'A woman at prayer · catacomb painting, Rome · late 3rd century · color copy, 1903', key='hands')),
    (314.2, IMG('boy-bird.jpg', 'A boy with a bird, his name lost · painted cloth, Egypt · 150–250', key='boy')),
    (319.5, IMG('pool.jpg', 'A Roman pool · Khemissa, Algeria · modern photograph', key='pool')),
    (328.0, CARD('Then I understood that he had been released from his punishment.', 'Perpetua', width=1100)),
    (333.6, IMG('lepcis-arch.jpg', 'Arch of the emperor Septimius Severus · Lepcis Magna, Libya', key='arch')),
    (339.7, IMG('bearded-man.jpg', FATHER, key='beard')),
    (347.6, IMG('amphitheater-2.jpg', 'The amphitheater, Carthage · modern photograph', key='amphitheater-2')),
    (353.0, IMG('prizes.jpg', 'Prizes won at athletic games · marble · 2nd century', key='prizes')),
    (358.0, CARD('And I understood that I would be fighting not with beasts but against the devil, and I knew that the victory was mine.', 'Perpetua')),
    (367.6, IMG('account-end.jpg', 'Where her own words end · ' + ACCOUNT, key='account-end')),
    (376.1, NAME([('Felicitas', 2.9)], sub='told by the unnamed writer')),
    (381.0, IMG('maids.jpg', 'A maid at work, her name lost · mosaic from Carthage · 4th century', key='maid-face')),
    (390.4, IMG('collar.jpg', 'Metal collar of an enslaved woman · Bulla Regia, Tunisia · about the 4th century', key='collar')),
    (394.0, IMG('sousse-shepherd.jpg', 'The Good Shepherd · from a Christian catacomb, Sousse, Tunisia', fit=(1.0, 1.06, 0.5))),
    (400.3, IMG('el-jem-corridor.jpg', 'A passage in the amphitheater at El Jem, Tunisia · 3rd century', key='corridor')),
    (406.4, CARD('If you suffer like this now, what will you do when you are thrown to the beasts, which you scorned when you refused to sacrifice?', 'A prison attendant')),
    (416.7, CARD('What I suffer now, I suffer myself. But there, another will be in me who will suffer for me, because I will be suffering for him.', 'Felicitas')),
    (427.0, IMG('tunic.jpg', 'A child’s tunic · Egypt · 4th–7th century', key='tunic-2')),
    (434.4, IMG('lepcis-road.jpg', 'A Roman road in North Africa · Lepcis Magna, Libya · modern photograph', key='road')),
    (443.0, CARD('You judge us, but God will judge you.', 'The men, to the governor', width=1000)),
    (448.4, IMG('theater.jpg', 'Seats of the Roman theater, Carthage · much rebuilt · modern photograph', key='seats')),
    (460.0, IMG('makthar-arena.jpg', 'A small amphitheater · Makthar, Tunisia · modern photograph', key='arena')),
    (466.9, IMG('ravenna-procession.jpg', 'Later imagining · Perpetua and Felicitas, side by side · mosaic, Ravenna · 6th century', key='side-by-side')),
    (474.0, IMG('ravenna-medallions.jpg', 'Later imagining · Perpetua and Felicitas · mosaic, Ravenna · about three centuries later', key='medallions')),
    (480.9, CARD('Stand firm in the faith, and love one another, all of you, and do not let our sufferings make you stumble.', 'Perpetua')),
    (489.4, IMG('amphitheater-3.jpg', 'The amphitheater, Carthage · modern photograph', key='amphitheater-3')),
    (499.9, IMG('ladder.jpg', LADDER, key='ladder-2')),
    (507.2, NAME([('Perpetua · Felicitas', 0), ('Saturus · Revocatus', 0.8), ('Saturninus · Secundulus', 1.6)], sub='Secundulus had died in prison')),
    (514.4, IMG('makthar-arena.jpg', 'A small amphitheater · Makthar, Tunisia · modern photograph', key='arena-2')),
    (521.5, IMG('slippers.jpg', 'A child’s slippers · Egypt · perhaps 1st century', key='slippers')),
    (527.4, END),
], DURATION)
