from briefvideo import *

SERIES = 'The Church and My Family'
AUDIO = 'Sandbox/Brief-Videos/episodes/the-church-and-my-family/audio/the-church-and-my-family.mp3'
DURATION = 675.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(10, 52, 27, 49, 12600)
CITY.update({
    'Akmoneia': (29.77, 38.68), 'Neocaesarea': (36.95, 40.59), 'Caesarea': (34.89, 32.50),
    'Laodicea': (32.37, 38.20), 'Olympos': (30.47, 36.40),
})
NOW = {'Akmoneia': 'near Uşak, Turkey', 'Neocaesarea': 'now Niksar, Turkey', 'Caesarea': 'in Palestine · now in Israel',
       'Laodicea': 'now Ladik, by Konya, Turkey', 'Olympos': 'near Antalya, Turkey'}
BLACK, MED = ('Black Sea', (34.0, 43.2)), ('Mediterranean Sea', (31.0, 34.6))
PHRYGIA, PONTUS = ('Phrygia', (30.6, 37.9)), ('Pontus', (35.0, 40.75))
CAPPADOCIA, LYCIA = ('Cappadocia', (35.6, 38.3)), ('Lycia', (29.7, 36.75))
ALL = ((33.2, 39.4), 19)
WEST = ((31.4, 38.7), 13)
SOUTH = ((34.6, 36.7), 26)
DARK = (26, 24, 22)
CLEVELAND = 'marble · probably Anatolia, about 280–290'
MAMA = 'near Laodicea, central Anatolia'
BINBIR = 'later church · Binbirkilise, central Anatolia'


def AREA(names, start, end, **more):
    return PLACES(names, (start, end), now=NOW, **more)


timeline([
    (0.0, OPENING(IMG('phrygia-hills.jpg', '', key='hills'), 'The Church and My Family', 'The Christians of Anatolia, about 240 to 315')),
    (4.42, AREA(['Akmoneia'], ALL, WEST, label_at={'Akmoneia': 2.0}, notes=[BLACK, MED, PHRYGIA])),
    (8.9, IMG('soldier.jpg', 'Tatianos and Tation, on their gravestone · Phrygia, 2nd century', fit=(1, 1.06, 0.45))),
    (12.6, IMG('soldier.jpg', 'Not the family in the story, whose stone we cannot show', key='family')),
    (19.26, NAME([('Χρειστιανοί', 1.2), ('“Christians”', 3.2)], sub='the last word on Aurelia Julia’s stone, as it is spelled there')),
    (23.78, IMG('votive.jpg', 'A stone set up to Zeus · Phrygia, 2nd–3rd century', fit=(1, 1.06, 0.45))),
    (31.0, IMG('door-stone.jpg', 'A Phrygian gravestone, carved like the door of a house', fit=(1, 1.06, 0.45))),
    (33.6, IMG('door-stone.jpg', 'On its panels: a pruning hook, a comb and mirror, a basket on a table', key='door-panels')),
    (37.52, IMG('konya-family.jpg', 'People at a table, on a gravestone found at Konya', key='table')),
    (47.32, NAME([('koimeterion', 0.7), ('“a sleeping place”', 2.4)])),
    (51.46, IMG('jonah-asleep.jpg', f'Jonah asleep under the vine · {CLEVELAND}', key='asleep')),
    (54.46, IMG('account-to-god.jpg', 'A later stone, from Laodicea: whoever buries another here “will give account to God”', key='account')),
    (59.54, IMG('two-people.jpg', f'A couple on their gravestone · {MAMA}', fit=(1, 1.06, 0.45))),
    (63.54, QUOTECARD('with the living God, both now and on the day of judgment', 'A family’s tomb, Phrygia · 3rd century', bg=DARK)),
    (68.64, AREA(['Akmoneia', 'Neocaesarea'], ALL, ALL, label_at={'Akmoneia': 0, 'Neocaesarea': 5.0}, line=('Akmoneia', 'Neocaesarea', 1.0), notes=[BLACK, PHRYGIA, PONTUS])),
    (78.82, IMG('niksar-castle.jpg', 'Niksar, once Neocaesarea · photograph published 1906 · the castle is medieval', key='castle')),
    (85.08, IMG('niksar-hills.jpg', 'Hills near Niksar · photograph published 1906', key='niksar-hills')),
    (94.12, AREA(['Neocaesarea', 'Caesarea'], SOUTH, SOUTH, label_at={'Neocaesarea': 0, 'Caesarea': 2.6}, line=('Neocaesarea', 'Caesarea', 0.6), notes=[MED, PONTUS])),
    (99.48, IMG('caesarea.jpg', 'The Roman aqueduct at Caesarea in Palestine, where Origen taught', key='caesarea')),
    (106.22, IMG('inkwell.jpg', 'Clay inkwell · Roman, 1st–2nd century', key='inkwell')),
    (112.0, IMG('shepherd.jpg', f'The Good Shepherd · {CLEVELAND}', fit=(1, 1.06, 0.45))),
    (116.66, IMG('shepherd.jpg', '', key='shepherd-face')),
    (121.38, IMG('jonah-praying.jpg', f'Jonah praying · {CLEVELAND}', key='praying')),
    (126.88, IMG('gregory.jpg', 'Later imagining · Gregory of Neocaesarea · Constantinople, about 1000', key='gregory')),
    (134.28, IMG('woman-1.jpg', f'A woman, name not known · {CLEVELAND}', key='woman-1')),
    (139.36, IMG('brother.jpg', 'A gravestone set up “for Gaius, his brother” · Laodicea', key='brother')),
    (145.56, IMG('niksar-keep.jpg', 'Medieval walls at Niksar · photograph published 1906', key='keep')),
    (153.4, QUOTECARD('life, the cause of all who live', 'Of the Holy Spirit · declaration of faith, church of Neocaesarea', bg=DARK)),
    (158.64, IMG('letter.jpg', 'A letter on papyrus, in Greek · Egypt, early 3rd century', key='letter')),
    (167.48, AREA(['Neocaesarea'], ALL, ((37.0, 41.2), 12), label_at={'Neocaesarea': 0}, notes=[BLACK, PONTUS])),
    (172.74, IMG('amasya.jpg', 'Above Amasya, a city of Pontus · photographed 1861', key='amasya')),
    (177.88, IMG('letter.jpg', 'A letter on papyrus, in Greek · Egypt, early 3rd century', key='letter-2')),
    (184.38, IMG('bowl.jpg', 'Clay bowl · Tarsus, southern Anatolia · 1st century', key='bowl')),
    (189.86, IMG('votive.jpg', 'A stone set up to Zeus · Phrygia, 2nd–3rd century', key='votive')),
    (194.14, IMG('jug.jpg', 'Clay jug · Tarsus, southern Anatolia · 1st century', fit=(1, 1.06, 0.45))),
    (200.7, IMG('amasya-rock.jpg', 'Royal tombs cut in the rock above Amasya, in Pontus · photographed 1861', key='rock')),
    (214.48, IMG('isaurian-hill.jpg', 'Open country, southern Anatolia · photograph published 1906', key='country')),
    (223.74, QUOTECARD('There is no sin in her that deserves death', 'Deuteronomy 22:26, in Gregory’s letter', bg=DARK)),
    (233.42, QUOTECARD('and there was no one to help her', 'Deuteronomy 22:27, in Gregory’s letter', bg=DARK)),
    (237.82, IMG('isaurian-hill.jpg', 'Open country, southern Anatolia · photograph published 1906', key='country-2')),
    (241.54, IMG('earrings.jpg', 'Gold earrings · Anatolia, 1st century BC–2nd century AD', key='earrings')),
    (247.28, NAME([('pleonexia', 0.2), ('“wanting more”', 1.6)])),
    (251.0, IMG('door-stones.jpg', 'A Phrygian gravestone, carved like the doors of a house', key='doors-close')),
    (255.4, NAME([('Achan', 0.3)], sub='the book of Joshua, chapter 7')),
    (261.06, IMG('rock.jpg', 'Rock and pines, probably in the Phrygian valley · modern photograph', key='rock-pines')),
    (268.69, IMG('earrings.jpg', 'Gold earrings · Anatolia, 1st century BC–2nd century AD', key='earrings-2')),
    (272.02, IMG('church-porch.jpg', f'A blocked doorway · {BINBIR}', key='porch')),
    (281.78, IMG('key.jpg', 'Bronze ring key · Roman, 3rd–4th century', key='key')),
    (285.02, IMG('votive.jpg', 'Oxen at the plow, on a stone from Phrygia · 2nd–3rd century', key='votive-oxen')),
    (290.0, IMG('oxen.jpg', f'Two oxen and a plough · a man’s gravestone for his mother · {MAMA}', key='oxen')),
    (294.0, IMG('cloaked-man.jpg', 'A man in a cloak · gravestone from Phrygia · about 200–250', key='cloak')),
    (301.12, IMG('maeander.jpg', 'Springs of the Maeander, in Phrygia · photograph published 1908', key='ford')),
    (306.02, IMG('door-stones.jpg', 'A Phrygian gravestone, carved like the doors of a house', key='doors')),
    (313.0, QUOTECARD('Boradoi and Goths to others', 'Gregory’s letter', bg=DARK)),
    (319.42, IMG('amasya.jpg', 'Above Amasya, a city of Pontus · photographed 1861', key='amasya-2')),
    (328.36, IMG('niksar-hills.jpg', 'Hills near Niksar · photograph published 1906', key='niksar-hills-2')),
    (334.6, IMG('niksar-castle.jpg', 'Niksar, once Neocaesarea · photograph published 1906 · the castle is medieval', key='castle-2')),
    (342.82, QUOTECARD('forgetting that they were people of Pontus, and Christians', 'Gregory’s letter', bg=DARK)),
    (347.7, NAME([('Euphrosynus', 0.2)], sub='the brother whom Gregory sent to the other church')),
    (352.4, IMG('letter.jpg', 'A letter on papyrus, in Greek · Egypt, early 3rd century', key='letter-4')),
    (356.08, IMG('church-window.jpg', f'A window · {BINBIR}', key='window')),
    (360.4, IMG('church-arches.jpg', f'A ruined church · Binbirkilise, central Anatolia · built after this story', key='arches')),
    (367.22, IMG('door-stone.jpg', 'A Phrygian gravestone, carved like the door of a house', key='door-close')),
    (375.12, IMG('letter.jpg', 'A letter on papyrus, in Greek · Egypt, early 3rd century', key='letter-3')),
    (380.0, NAME([('hoi hypostrephontes', 0.4), ('“those who are turning back”', 2.0)])),
    (384.6, IMG('jonah-praying.jpg', f'Jonah praying · {CLEVELAND}', key='praying-2')),
    (391.28, IMG('inkwell.jpg', 'Clay inkwell · Roman, 1st–2nd century', key='inkwell-2')),
    (398.12, IMG('abercius.jpg', 'It speaks of bread and the cup · epitaph of Abercius, a Christian of Phrygia, about 200 · cast', key='abercius')),
    (403.94, AREA([], ALL, ALL, notes=[BLACK, MED, PHRYGIA, PONTUS, CAPPADOCIA, LYCIA])),
    (409.42, IMG('decius.jpg', 'The emperor Decius, 249–251 · marble, Rome', fit=(1, 1.06, 0.45))),
    (419.22, IMG('erciyes.jpg', 'Mount Erciyes, in Cappadocia · modern photograph', key='erciyes')),
    (434.08, IMG('canyon.jpg', 'Ulubey Canyon, in Phrygia · modern photograph', key='canyon')),
    (437.56, NAME([('Novatian', 0.8)], sub='an elder of the church in Rome')),
    (442.66, IMG('man-1.jpg', f'A man, name not known · {CLEVELAND}', key='man-1')),
    (451.26, IMG('canyon-river.jpg', 'Ulubey Canyon, in the new prophets’ own country · modern photograph', key='canyon-river')),
    (456.4, IMG('maeander.jpg', 'Springs of the Maeander, in Phrygia · photograph published 1908', key='water')),
    (462.02, IMG('church-basin.jpg', f'A font · {BINBIR}', key='basin')),
    (468.2, IMG('crescens.jpg', 'A family’s stone for their father · probably Christian, 3rd century · Laodicea', key='crescens')),
    (474.02, IMG('jonah-up.jpg', f'Jonah cast up alive · {CLEVELAND}', key='jonah-up')),
    (480.15, IMG('sunset.jpg', 'Fields in the Phrygian valley · modern photograph', key='sunset')),
    (486.88, IMG('tree.jpg', 'Fields in the Phrygian valley · modern photograph', key='tree')),
    (491.3, AREA(['Olympos'], ALL, ((31.0, 37.0), 11), label_at={'Olympos': 2.6}, notes=[MED, LYCIA, PHRYGIA])),
    (497.14, IMG('phaselis.jpg', 'The harbor of Phaselis, along the coast from Olympos', key='phaselis')),
    (503.0, IMG('patara.jpg', 'The shore at Patara, in Lycia · photographed 1881–82', key='patara')),
    (506.92, IMG('jonah-up.jpg', f'Jonah cast up alive · {CLEVELAND}', key='jonah-face')),
    (516.56, IMG('temple.jpg', 'The temple of Zeus at Aizanoi, in Phrygia · begun about 92', key='temple')),
    (521.2, IMG('patara-gate.jpg', 'A Roman gate at Patara, in Lycia, about 100 · photographed 1881–82', key='gate')),
    (525.8, IMG('lycian-tombs.jpg', 'Fallen stones and tombs at Pinara, in Lycia · photographed 1881–82', key='tombs')),
    (529.66, IMG('temple.jpg', 'The temple of Zeus at Aizanoi, in Phrygia · begun about 92', key='temple-2')),
    (535.6, IMG('shepherd.jpg', f'The Good Shepherd · {CLEVELAND}', key='shepherd-2')),
    (539.0, QUOTECARD('undying and unharmed', 'Methodius, On the Resurrection', bg=DARK)),
    (542.34, IMG('theodote.jpg', 'A gravestone for “Theodote, their sister, a virgin” · probably Christian · central Anatolia', key='theodote')),
    (548.0, IMG('papyrus.jpg', 'A scrap of Methodius’s Banquet, with words from Thekla’s speech · papyrus, 5th–6th century', key='papyrus')),
    (554.38, IMG('woman-2.jpg', f'A woman, name not known · {CLEVELAND}', key='woman-2')),
    (565.62, NAME([('christos', 1.2), ('“anointed”', 3.0)])),
    (569.86, IMG('man-2.jpg', f'A man, name not known · {CLEVELAND}', key='man-2')),
    (573.86, IMG('woman-3.jpg', f'A woman, name not known · {CLEVELAND}', key='woman-3')),
    (579.62, QUOTECARD('Death has been taken away', 'Thekla’s song, in Methodius’s Banquet', bg=DARK)),
    (583.68, IMG('diocletian.jpg', 'The emperor Diocletian · coin of 296', key='diocletian')),
    (589.0, IMG('phrygia-hills.jpg', 'The hills of Phrygia · modern photograph', key='hills-2')),
    (602.48, IMG('gennadios.jpg', 'Gravestone of Gennadios, a pastor killed for his faith · set up by his father and mother · central Anatolia', key='gennadios')),
    (611.56, IMG('maximinus.jpg', 'The emperor Maximinus · coin, 310–313', key='maximinus')),
    (620.74, IMG('soldier.jpg', 'Tatianos, a soldier, on his gravestone · Phrygia, 2nd century', key='soldier')),
    (626.54, IMG('eugenius-left.jpg', 'The stone coffin of Julius Eugenius · photograph published 1928', key='eugenius-left')),
    (632.46, AREA(['Laodicea'], ALL, WEST, label_at={'Laodicea': 2.0}, notes=[BLACK, MED, PHRYGIA])),
    (641.24, IMG('church-arches.jpg', 'His church is lost. A later one, at Binbirkilise, central Anatolia', key='arches-2')),
    (645.24, IMG('church-nave.jpg', f'A ruined nave · {BINBIR}', key='nave')),
    (651.18, IMG('eugenius-wide.jpg', 'The stone coffin of Julius Eugenius · Laodicea, about 340', key='eugenius-wide')),
    (655.86, IMG('eugenius.jpg', 'His story, in his own words · photograph published 1928', key='eugenius')),
    (662.42, IMG('eugenius.jpg', 'The last words: “of my family”', key='eugenius-end')),
    (668.4, END),
], DURATION)
