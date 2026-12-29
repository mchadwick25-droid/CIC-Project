from briefvideo import *

SERIES = 'Psalms at the Ninth Hour'
AUDIO = 'Sandbox/Brief-Videos/episodes/psalms-at-the-ninth-hour/audio/psalms-at-the-ninth-hour.mp3'
DURATION = 731.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(-3, 44, 23, 47, 12600)
CITY.update({
    'Alexandria': (29.9, 31.2), 'Nitria': (30.38, 30.85), 'Scetis': (30.35, 30.42), 'Tabennisi': (32.6, 26.15),
    'Oxyrhynchus': (30.65, 28.54), 'Antinoë': (30.88, 27.81), 'Constantinople': (28.97, 41.01), 'Rome': (12.5, 41.9),
    'Marseille': (5.37, 43.3), 'Monte Cassino': (13.81, 41.49),
})
NOW = {'Scetis': 'now Wadi Natrun', 'Nitria': 'near Damanhur', 'Tabennisi': 'near Dishna, roughly', 'Oxyrhynchus': 'now al-Bahnasa',
       'Antinoë': 'now Sheikh Ibada', 'Constantinople': 'now Istanbul', 'Marseille': 'in Gaul, now France', 'Monte Cassino': 'Benedict’s monastery'}
SEA_NOTE = ('Mediterranean Sea', (29.4, 33.2))
DELTA, EGYPT = ((30.6, 30.7), 4.6), ((31.0, 28.9), 14)
DARK = (26, 24, 22)

JEREMIAH = 'Ruins of a monastery, Saqqara · 5th–9th century · photographed about 1908'
THEBES = 'Ruins of a monastery at Thebes · about 600 · photographed 1912–14'
BAWIT = 'Copy of a wall painting, monastery of Bawit · 6th–8th century'


def AREA(names, end, start=((31.0, 29.6), 17), **more):
    return PLACES(names, (start, end), now=NOW, **more)


timeline([
    (0.0, OPENING(IMG('nile.jpg', '', key='nile'), 'Psalms at the Ninth Hour', 'The Desert Monastics of Egypt, about 320–430')),
    (4.4, AREA(['Alexandria', 'Nitria'], DELTA, label_at={'Nitria': 2.6}, below=('Nitria',))),
    (13.4, IMG('saqqara-1.jpg', JEREMIAH, key='land-in')),
    (17.94, IMG('loom-pit.jpg', 'A weaver’s pit in a monastery at Thebes · about 600', key='land-in')),
    (22.82, IMG('three-monks.jpg', BAWIT, key='monks3')),
    (26.06, IMG('david-harp.jpg', 'David, singer of psalms · copy of a wall painting, Bawit · 6th–8th century', key='david')),
    (31.18, QUOTECARD('You can stand and hear the psalms rising from every dwelling, until you believe you are in Paradise, high above the world.', 'Palladius', bg=DARK, width=1300)),
    (40.96, IMG('palms-hamarneh.jpg', 'Palm trees in Egypt · photographed 1849–50', key='palms')),
    (52.3, IMG('village-hamarneh.jpg', 'An Egyptian village · photographed 1849–50', key='land-in')),
    (61.94, IMG('bible-sherd.jpg', 'Bible verses copied on a piece of pottery · Thebes, about 600', key='sherd')),
    (66.44, QUOTECARD('Go, sell what you have and give to the poor, and come, follow me.', 'Jesus, in the Gospel of Matthew', bg=DARK, width=1200)),
    (72.9, IMG('village-erment.jpg', 'An Egyptian village · photographed 1849–50', key='land-out')),
    (80.2, IMG('sister-helen.jpg', 'Gravestone of “Sister Helen” · Egypt, 3rd–7th century', fit=(1.0, 1.05, 0.5))),
    (86.54, IMG('cliffs-siout.jpg', 'Desert hills above the Nile · photographed 1849–50', key='land-in')),
    (90.12, NAME([('The Life of Antony', 0.4)], sub='by Athanasius, bishop of Alexandria')),
    (98.04, IMG('hymn-sherd.jpg', 'A hymn on a piece of pottery · Thebes, about 600', key='sherd')),
    (104.6, IMG('village-fields.jpg', 'Village and fields near Bawit · photographed about 1902', key='pan')),
    (116.78, AREA(['Tabennisi', 'Alexandria'], EGYPT)),
    (120.8, IMG('luxor.jpg', 'Roman wall painting, Luxor · an army camp from about 300 · modern photograph', key='object')),
    (126.78, IMG('store-bin.jpg', 'Storage jars in a monastery at Thebes · about 600', key='land-in')),
    (133.7, AREA(['Tabennisi'], ((32.4, 26.4), 6), start=EGYPT)),
    (140.04, IMG('storeroom-jars.jpg', 'Storage jars in a monastery at Thebes · about 600', key='land-in')),
    (150.2, QUOTECARD('Let us be equal, from the least to the greatest, the rich and the poor alike.', 'Horsiesius', bg=DARK, width=1200)),
    (160.12, IMG('nile-philae.jpg', 'The Nile · photographed 1853–54', key='nile')),
    (164.72, IMG('epiphanius-rooms.jpg', THEBES, key='land-in')),
    (175.04, IMG('women-letter.jpg', 'A letter from two women, Maria and Susanna · Thebes, early 600s', key='sherd')),
    (180.1, AREA(['Oxyrhynchus', 'Antinoë'], ((31.0, 28.2), 5), start=EGYPT, label_at={'Oxyrhynchus': 2.3, 'Antinoë': 8.6}, below=('Antinoë',))),
    (193.0, IMG('tunic.jpg', 'Linen tunic · Egypt, 4th–7th century', key='object')),
    (205.22, IMG('lock-and-key.jpg', 'Lock, key and latch from a monastery at Thebes · about 600', key='pan')),
    (208.1, AREA(['Scetis', 'Alexandria', 'Nitria'], DELTA, start=EGYPT, below=('Scetis',))),
    (212.74, IMG('pamoun.jpg', 'Apa Pamoun, a monk · copy of a wall painting, Bawit · 6th–8th century', key='pamoun')),
    (217.96, IMG('macarius-manuscript.jpg', 'Page from the library of St Macarius, Scetis · medieval', key='page')),
    (225.86, IMG('thebes-hills.jpg', 'Desert edge at Thebes · photographed 1912–14', key='pan')),
    (231.74, NAME([('the kingdom of heaven', 0)], sub='the end of the journey')),
    (238.04, IMG('cell-wall.jpg', 'A room in a monastery at Thebes · about 600', key='land-in')),
    (242.68, NAME([('a pure heart', 0), ('and a pure heart is love', 2.1)])),
    (247.82, IMG('granary.jpg', 'Underground store in a monk’s cell, Thebes · about 600', key='land-out')),
    (255.68, QUOTECARD('What you gain by fasting is less than what you lose by anger. And the good of reading is not as great as the harm of despising your brother.', 'The elder, as Cassian retells him', bg=DARK, width=1300)),
    (267.32, IMG('psalter-1.jpg', 'The Psalms in Coptic · papyrus, about 600', key='page')),
    (281.04, IMG('lamp-red.jpg', 'Clay lamp · Egypt, 4th century', fit=(1.0, 1.06, 0.5))),
    (289.34, IMG('monks-wall.jpg', 'Monks painted on a wall at Bawit · 6th–8th century', key='wall-top')),
    (295.3, IMG('palm-strips.jpg', 'Plaited palm leaf for baskets · monk’s cell, Thebes · about 600', key='pan')),
    (299.32, IMG('psalter-2.jpg', 'The Psalms in Coptic · papyrus, about 600', key='page')),
    (304.2, IMG('chalice.jpg', 'Bronze chalice · Egypt, 5th–6th century', fit=(1.0, 1.06, 0.5))),
    (311.98, IMG('letter-sherd.jpg', 'Writing on a piece of pottery · Thebes, 600s', key='sherd')),
    (319.16, QUOTECARD('O God, come to my help.', 'Psalm 70', bg=DARK)),
    (325.16, AREA(['Constantinople', 'Nitria'], ((28, 36.2), 27), start=((28, 36.2), 29), line=('Constantinople', 'Nitria', 1.0))),
    (330.74, NAME([('gluttony · lust · love of money', 4.6), ('sadness · anger · vanity · pride', 7.6), ('acedia', 11.1)], sub='the tempting thoughts, as the narration gives them')),
    (345.2, IMG('window-light.jpg', 'Window from a monastery at Thebes · about 600', key='object')),
    (351.98, IMG('cell-wall.jpg', 'A room in a monastery at Thebes · about 600', key='land-out')),
    (359.38, IMG('barbegal.jpg', 'Aqueduct that fed the Roman watermills at Barbegal, Gaul · modern photograph', key='land-in')),
    (369.12, IMG('nile.jpg', 'The Nile · photographed 1853–54', key='land-out')),
    (375.64, NAME([('Love is its child', 0)], sub='Evagrius')),
    (378.68, IMG('three-monks.jpg', BAWIT, key='monks-out')),
    (384.02, IMG('epiphanius-towers.jpg', THEBES, key='land-in')),
    (388.0, IMG('work-baskets.jpg', 'Work baskets from a monastery at Thebes · about 600', fit=(1.0, 1.06, 0.5))),
    (396.7, IMG('lamp-dark.jpg', 'Clay lamp · Egypt, 4th–7th century', key='object')),
    (407.3, QUOTECARD('Have faith, my child. Your confession has set you free.', 'The old man', bg=DARK)),
    (413.2, IMG('saqqara-2.jpg', JEREMIAH, key='land-in')),
    (422.6, IMG('granary.jpg', 'Underground store in a monk’s cell, Thebes · about 600', key='land-in')),
    (429.74, QUOTECARD('O God, do not leave me. I have never done anything good before you. But by your grace, let me begin.', 'Arsenius', bg=DARK, width=1200)),
    (438.6, IMG('palms-nile.jpg', 'Palms beside the Nile · photographed 1853–54', key='palms')),
    (444.9, QUOTECARD('I pray to God that my heart may be pure with him and with everyone.', 'Sarah', bg=DARK, width=1200)),
    (451.36, IMG('saqqara-church.jpg', JEREMIAH, key='pan')),
    (459.2, AREA(['Scetis'], DELTA, start=EGYPT)),
    (464.82, IMG('basket.jpg', 'Palm-leaf basket · Egypt, 1st century BC–4th century AD', key='object')),
    (471.08, QUOTECARD('My sins are running out behind me, and I do not see them. And I have come today to judge someone else’s.', 'Moses', bg=DARK, width=1200)),
    (480.18, IMG('thebes-hills.jpg', 'Desert edge at Thebes · photographed 1912–14', key='pan')),
    (486.22, QUOTECARD('Why does this Ethiopian come and go among us?', 'Some of the fathers, in front of Moses', bg=DARK)),
    (489.68, QUOTECARD('I was afraid, but I said nothing.', 'Moses', bg=DARK)),
    (497.4, NAME([('Told by Palladius', 0)], sub='of a women’s house under the rule of Pachomius')),
    (502.88, IMG('spindle-whorl.jpg', 'Wooden spindle whorl · Egypt, 3rd–5th century', key='object')),
    (512.22, IMG('epiphanius-rooms.jpg', THEBES, key='land-out')),
    (523.8, IMG('lamp-dark.jpg', '', key='land-in')),
    (532.46, IMG('chalice.jpg', 'Bronze chalice · Egypt, 5th–6th century', fit=(1.06, 1.0, 0.5))),
    (537.57, IMG('saqqara-church.jpg', JEREMIAH, key='land-out')),
    (548.18, IMG('monks-wall.jpg', 'Monks painted on a wall at Bawit · 6th–8th century', key='wall-top')),
    (555.22, IMG('menas.jpg', 'Christ and Abbot Menas · painted panel, Bawit · 6th–8th century', key='menas')),
    (559.4, IMG('nile-philae.jpg', 'The Nile · photographed 1853–54', key='land-in')),
    (566.78, IMG('store-bin.jpg', 'Storage jars in a monastery at Thebes · about 600', key='land-out')),
    (572.42, IMG('letter-paphnutius.jpg', 'Another letter to a monk Paphnutius · papyrus, 4th century', key='page')),
    (580.82, QUOTECARD('Though I have not come to your feet in body, I have come to your feet in spirit.', 'Valeria', bg=DARK, width=1200)),
    (587.24, IMG('theophilus.jpg', 'Theophilus, bishop of Alexandria · papyrus, about 6th century', fit=(1.0, 1.08, 0.4))),
    (593.8, NAME([('God has no body', 0.4)], sub='the letter of Theophilus')),
    (602.42, IMG('christ-saqqara.jpg', 'Christ · copy of a monk’s cell painting, Saqqara', key='hands')),
    (611.26, IMG('christ-bawit.jpg', 'Christ enthroned · painted niche, Bawit · 6th–7th century', key='niche')),
    (615.34, AREA(['Scetis'], DELTA, start=EGYPT)),
    (621.58, IMG('cell-wall.jpg', 'A room in a monastery at Thebes · about 600', key='land-in')),
    (626.7, QUOTECARD('They have taken my God away from me, and I have no one to hold on to. I do not know whom to worship.', 'Serapion', bg=DARK, width=1200)),
    (636.0, AREA(['Scetis', 'Nitria', 'Alexandria'], DELTA, start=((30.6, 30.7), 5.4), line=('Scetis', 'Alexandria', 2.4))),
    (642.8, IMG('theophilus.jpg', 'Theophilus, bishop of Alexandria · papyrus, about 6th century', key='theo')),
    (651.08, AREA(['Nitria', 'Alexandria'], DELTA, start=EGYPT, below=('Nitria',))),
    (662.36, IMG('saqqara-2.jpg', JEREMIAH, key='land-out')),
    (673.24, AREA(['Alexandria', 'Marseille'], ((18, 37), 38), start=((18, 37), 42), label_at={'Marseille': 3.7}, notes=[('Mediterranean Sea', (18.5, 34.8))])),
    (683.46, IMG('david-harp.jpg', 'David, singer of psalms · copy of a wall painting, Bawit · 6th–8th century', key='david-2')),
    (689.7, AREA(['Rome', 'Monte Cassino'], ((13.2, 41.4), 14), start=((14, 40), 24), below=('Monte Cassino',))),
    (695.74, IMG('macarius-manuscript.jpg', 'Page from the library of St Macarius, Scetis · medieval', key='page-2')),
    (702.94, AREA(['Scetis'], DELTA, start=EGYPT)),
    (706.6, IMG('bishoi-domes.jpg', 'Monastery of St Bishoi, Wadi Natrun · photographed about 1911', key='land-in')),
    (716.24, IMG('macarius-today.jpg', 'Inside St Macarius’s monastery, Wadi Natrun, today · photographed 2016', key='dome')),
    (724.4, END),
], DURATION)
