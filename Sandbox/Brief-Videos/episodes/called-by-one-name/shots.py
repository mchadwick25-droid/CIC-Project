from briefvideo import *

SERIES = 'Called by One Name'
AUDIO = 'Sandbox/Brief-Videos/episodes/called-by-one-name/audio/called-by-one-name.mp3'
DURATION = 600.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(5, 52, 27, 46, 12600)
CITY.update({
    'Edessa': (38.79, 37.15), 'Nisibis': (41.22, 37.07), 'Amida': (40.23, 37.91), 'Singara': (41.86, 36.32),
    'Nicaea': (29.72, 40.43), 'Seleucia-Ctesiphon': (44.58, 33.09), 'Antioch': (36.16, 36.2), 'Jerusalem': (35.23, 31.78),
})
NOW = {'Edessa': 'now Şanlıurfa, Turkey', 'Nisibis': 'now Nusaybin, Turkey', 'Amida': 'now Diyarbakır, Turkey',
       'Singara': 'now Sinjar, Iraq', 'Nicaea': 'now İznik, Turkey', 'Seleucia-Ctesiphon': 'near Baghdad, Iraq'}
ROME, PERSIA = ('Roman Empire', (36.6, 34.6)), ('Persian Empire', (44.6, 35.4))
SEA_NOTE = ('Mediterranean Sea', (31.5, 34.2))
EUPHRATES, TIGRIS = ('Euphrates', (39.6, 35.45)), ('Tigris', (43.1, 36.75))
WIDE = ((36.5, 36.6), 30)
DARK = (26, 24, 22)


def AREA(names, end, start=WIDE, **more):
    return PLACES(names, (start, end), now=NOW, **more)



ORPHEUS = 'Orpheus with his lyre · floor of a tomb, Edessa · dated 194'
MEN = 'Family mosaic from a tomb · Edessa'
DURA_WOMEN = 'Women carrying lights · church at Dura-Europos, Syria · about 240'
JACOB = 'Church of Jacob, Nisibis · built 359, much altered · photographed 1911'
SYNAGOGUE = 'Synagogue at Dura-Europos, Syria · about 244'

timeline([
    (0.0, OPENING(IMG('orpheus.jpg', '', key='orpheus-open'), 'Called by One Name', 'The Syriac Christians of Edessa and Nisibis, about 200 to 410')),
    (4.9, IMG('edessa-men.jpg', MEN, key='men')),
    (10.78, AREA(['Edessa'], ((40.2, 35.8), 17), notes=[ROME, PERSIA, EUPHRATES, TIGRIS])),
    (17.66, IMG('salum.jpg', 'Shalum, her name beside her in Syriac · tomb mosaic, Edessa', key='salum')),
    (23.48, IMG('column.jpg', 'Column on the citadel of Edessa · about 200 · photographed 1911', key='column')),
    (30.98, IMG('edessa-men.jpg', MEN, key='men-2')),
    (42.8, QUOTECARD('Only believe, and then you will be able to know everything.', 'Avida’s friends', bg=DARK)),
    (48.93, QUOTECARD('I cannot believe unless I am convinced.', 'Avida', bg=DARK)),
    (53.68, IMG('orpheus.jpg', ORPHEUS, key='lyre')),
    (62.56, IMG('healing-dura.jpg', 'Christ and a man who could not walk · church at Dura-Europos, Syria · about 232', key='healing')),
    (76.22, IMG('women-dura.jpg', 'A painted star · church at Dura-Europos, Syria · about 240', key='star')),
    (84.36, IMG('citadel.jpg', 'The citadel of Edessa · columns of about 200 · photographed 1911', key='citadel')),
    (96.32, QUOTECARD('withdraw from them… and give them over to the judgment of God', 'Bardaisan, on the Christians of Edessa', bg=DARK, width=1200)),
    (101.56, IMG('cross-mosaic.jpg', 'A cross in mosaic · northern Syria · 4th–5th century', fit=(0.96, 1.04, 0.35))),
    (107.58, QUOTECARD('Wherever we are, we are all called by the one name of Christ.', 'Bardaisan', bg=DARK, width=1200)),
    (112.92, IMG('edessa-view.jpg', 'The later town on the site of Edessa · photographed 1911', key='view')),
    (118.1, IMG('nlr.jpg', 'Eusebius’s history, in Syriac · copied in 462', fit=(1.0, 1.04, 0.4))),
    (127.02, IMG('abgar-coin.jpg', 'A later King Abgar of Edessa · coin, about 240', fit=(1.0, 1.05, 0.4))),
    (134.66, QUOTECARD('I have a very small yet noble city, and it is enough for us both.', 'King Abgar’s letter, as Eusebius gives it', bg=DARK)),
    (141.52, IMG('abgar-icon.jpg', 'Later imagining · King Abgar, in a later form of the legend · icon, Sinai, 10th century', fit=(1.0, 1.05, 0.4))),
    (150.06, IMG('edessa-411.jpg', 'Syriac writing · copied at Edessa, 411', key='edessa-411')),
    (162.78, IMG('boat-dura.jpg', 'Christ on the water · church at Dura-Europos, Syria · about 232', key='boat')),
    (170.06, IMG('palmyra-veil.jpg', 'Portrait of a woman · Palmyra, Syria · 2nd century', key='veil')),
    (180.24, IMG('women-dura.jpg', DURA_WOMEN, key='women')),
    (190.2, IMG('tombs.jpg', 'Rock tombs of the people of Edessa · modern photograph', key='tombs')),
    (195.98, IMG('edessa-411.jpg', 'Syriac writing · copied at Edessa, 411', key='edessa-411-b')),
    (206.6, IMG('lamp.jpg', 'Silver lamp and stand · perhaps Syria · late 4th century', key='lamp')),
    (211.38, IMG('bowl.jpg', 'Silver bowl · perhaps Syria · 4th–5th century', key='bowl')),
    (216.1, IMG('wool.jpg', 'Woven wool · Dura-Europos, Syria · 3rd century', key='wool')),
    (221.94, IMG('sinaitic.jpg', 'The Gospels in Syriac · 4th–5th century, with later writing on top', fit=(1.0, 1.06, 0.4))),
    (225.74, IMG('scroll-reader.jpg', 'A man reading from a scroll · ' + SYNAGOGUE[0].lower() + SYNAGOGUE[1:], fit=(1.0, 1.04, 0.4))),
    (232.92, IMG('four-gospel-leaf.jpg', 'Leaf of a Gospel woven from four, perhaps the Diatessaron · Dura-Europos, before 256', fit=(1.0, 1.04, 0.4))),
    (240.38, IMG('diocletian-coin.jpg', 'Diocletian, who began the persecution in 303 · gold coin, 293', key='coin')),
    (247.84, IMG('nisibis-hills.jpg', 'Hills near Nisibis · modern photograph', key='nisibis-hills')),
    (261.78, IMG('tombs.jpg', 'Rock tombs of the people of Edessa · modern photograph', key='tombs-2')),
    (264.62, IMG('women-dura.jpg', DURA_WOMEN, key='white')),
    (268.44, IMG('edessa-hills.jpg', 'Outside the walls of Edessa · photographed 1911', key='hills')),
    (278.24, AREA(['Nisibis', 'Nicaea'], ((35.5, 38.0), 19), label_at={'Nisibis': 2.4, 'Nicaea': 8.8}, line=('Nisibis', 'Nicaea', 7.3),
                  notes=[SEA_NOTE, ('Persian Empire', (43.4, 35.2))])),
    (289.52, IMG('nicaea-wall.jpg', 'Walls of Nicaea · 3rd century, rebuilt later · modern photograph', key='nicaea')),
    (293.92, QUOTECARD('begotten, not made', 'The Council of Nicaea, 325', bg=DARK)),
    (298.34, IMG('jacob-arches.jpg', JACOB, key='arches')),
    (303.9, IMG('ephrem-1500s.jpg', 'Later imagining · Ephrem · Russian book painting, 16th century', fit=(1.0, 1.05, 0.4))),
    (311.44, QUOTECARD('While he lay in his mother’s bosom, in his bosom lay all creation.', 'Ephrem', bg=DARK)),
    (317.32, IMG('jacob-capital.jpg', JACOB, key='capital')),
    (325.86, IMG('women-dura.jpg', DURA_WOMEN, key='women-2')),
    (329.38, QUOTECARD('To you, Lord, may the voice of chaste women be sweet!', 'Ephrem', bg=DARK)),
    (335.16, IMG('pearl.jpg', 'Pearl earring · Roman, 3rd century', key='pearl')),
    (346.86, QUOTECARD('Search out the sea, but do not search out the Lord of the sea!', 'The pearl, in Ephrem’s hymn', bg=DARK)),
    (352.58, IMG('shapur-head.jpg', 'Head of a Persian king · silver · 4th century', key='shapur')),
    (358.08, IMG('julian-rock.jpg', 'Persian kings and the god Mithra · rock carving, Iran · late 4th century', key='rock')),
    (364.8, IMG('jovian-coin.jpg', 'Jovian, the next emperor · gold coin, 363–364', fit=(0.96, 1.02, 0.35))),
    (369.32, IMG('jacob-door.jpg', JACOB, key='door')),
    (378.3, AREA(['Nisibis', 'Singara'], ((41.8, 36.0), 9), start=((41.4, 36.4), 12), label_at={'Singara': 2.6}, notes=[('Persia', (44.6, 34.9))])),
    (385.18, AREA(['Nisibis', 'Amida', 'Edessa'], ((40.2, 37.2), 7), start=((41.0, 36.8), 9), label_at={'Amida': 1.4, 'Edessa': 2.4},
                  below=('Nisibis',), line=('Nisibis', 'Amida', 0.4))),
    (389.44, IMG('nisibis-columns.jpg', 'Columns of Roman Nisibis · photographed 1911', key='columns')),
    (401.06, IMG('citadel.jpg', 'The citadel of Edessa · columns of about 200 · photographed 1911', key='citadel-2')),
    (405.2, IMG('nisibis-grain.jpg', 'Fields of grain near Nisibis · modern photograph', key='grain')),
    (417.42, QUOTECARD('What do you think of me?', 'Ephrem, as Palladius tells it', bg=DARK)),
    (423.22, IMG('bowl.jpg', 'Silver bowl · perhaps Syria · 4th–5th century', key='bowl-2')),
    (430.2, IMG('urfa.jpg', 'The later town on the site of Edessa · early 1900s', key='urfa')),
    (441.44, NAME([('Marcion', 0.5), ('Mani', 4.1), ('Bardaisan', 8.4)], sub='whose followers lived in Edessa')),
    (454.72, NAME([('“Palutians”', 1.9)], sub='after Palut, an early bishop of Edessa')),
    (461.0, IMG('cross-mosaic.jpg', 'A cross in mosaic · northern Syria · 4th–5th century', fit=(1.04, 0.96, 0.35))),
    (465.62, IMG('orpheus.jpg', ORPHEUS, key='orpheus-2')),
    (474.22, IMG('edessa-411.jpg', 'Syriac writing · copied at Edessa, 411', key='edessa-411-c')),
    (487.12, IMG('fish.jpg', 'The old fish pool, Edessa · photographed 1911', key='fish')),
    (497.8, IMG('redsea.jpg', 'The crossing of the Red Sea · ' + SYNAGOGUE[0].lower() + SYNAGOGUE[1:], key='redsea')),
    (506.36, NAME([('Ephrem, against the Jews of his own day', 0)], sub='from his hymns on unleavened bread')),
    (515.1, IMG('moses.jpg', 'Women and the child Moses · ' + SYNAGOGUE[0].lower() + SYNAGOGUE[1:], key='moses')),
    (523.44, AREA(['Seleucia-Ctesiphon'], ((43.2, 34.8), 13), label_at={'Seleucia-Ctesiphon': 3.6}, notes=[PERSIA, ('Tigris', (43.0, 36.3))])),
    (531.0, IMG('yazdgard.jpg', 'Yazdgard I, king in 410, hunting · silver plate', key='yazdgard')),
    (538.1, AREA(['Edessa', 'Seleucia-Ctesiphon'], ((41.4, 35.2), 14), label_at={'Seleucia-Ctesiphon': 0.4}, line=('Edessa', 'Seleucia-Ctesiphon', 1.4), notes=[ROME, ('Persian Empire', (46.0, 35.6))])),
    (545.14, NAME([('The birth of Christ', 4.2), ('The forty days’ fast', 6.2), ('Easter', 7.9)], sub='kept on the same days in every church')),
    (555.56, IMG('ctesiphon.jpg', 'Royal palace at the Persian capital · date disputed, 3rd–6th century · photographed 1909', key='ctesiphon')),
    (564.7, QUOTECARD('one God, and one Lord Jesus Christ, light from light, true God from true God', 'The bishops of Persia, 410', bg=DARK, width=1300)),
    (580.44, IMG('jacob-arches.jpg', JACOB, key='arches-2')),
    (586.36, QUOTECARD('I, Hosea, bishop of Nisibis, agree to all that is written above.', 'At the foot of the acts of 410', bg=DARK, width=1200)),
    (593.4, END),
], DURATION)
