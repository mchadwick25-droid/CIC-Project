import json
import briefvideo
from briefvideo import *

SERIES = 'The Stonemason’s Prayer'
AUDIO = 'Sandbox/Brief-Videos/episodes/the-stonemasons-prayer/audio/the-stonemasons-prayer.mp3'
DURATION = 632.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(5, 50, 27, 46, 12600)
CITY.update({
    'Bethlehem': (35.20, 31.70), 'Jerusalem': (35.23, 31.78), 'Capernaum': (35.575, 32.88), 'Aleppo': (37.16, 36.20),
    'Pella': (35.61, 32.45), 'Salamis': (33.90, 35.18), 'Rome': (12.5, 41.9), 'Neapolis': (35.26, 32.22),
    'Cyrrhus': (36.96, 36.74),
})
NOW = {'Aleppo': 'ancient Beroea', 'Neapolis': 'now Nablus', 'Salamis': 'near Famagusta', 'Pella': 'in Jordan',
       'Cyrrhus': 'in northern Syria'}


def with_jordan(draw_map):
    """The shared map, with the river Jordan, the Sea of Galilee and the Dead Sea drawn on it."""
    def basemap():
        im = draw_map(); d = ImageDraw.Draw(im)
        water = json.load(open(os.path.join(briefvideo.PICTURES, '..', 'jordan.json')))
        for line in water['river']:
            d.line([briefvideo.mxy(x, y) for x, y in line], fill=RIVER, width=5, joint='curve')
        for ring in water['lakes']:
            d.polygon([briefvideo.mxy(x, y) for x, y in ring], fill=SEA, outline=RIVER)
        return im
    return basemap


briefvideo.basemap = with_jordan(briefvideo.basemap)

SEA_NOTE = ('Mediterranean Sea', (30.8, 34.0))
LEVANT = ((34.6, 34.0), 13)
SPAN = ((24.8, 37.0), 34)
DARK = (26, 24, 22)


def AREA(names, start, end, **more):
    return PLACES(names, (start, end), now=NOW, **more)


BENCH = 'Stone benches along the wall · synagogue at Capernaum, Galilee · 4th–5th century'
DURA = 'synagogue at Dura-Europos, Syria · about 245'
SALAMIS = 'Church ruins at Salamis, Cyprus, the city where Epiphanius was bishop'
GALATIANS = 'Paul’s letter to the Galatians begins here · papyrus, Egypt · about 200'

timeline([
    (0.0, OPENING(IMG('cap-columns.jpg', '', key='columns'), 'The Stonemason’s Prayer', 'Ebionites and Nazoraeans in Palestine and Syria, about 150–450')),
    (5.14, IMG('cap-bench.jpg', BENCH, key='bench')),
    (10.86, IMG('sinaiticus-open.jpg', 'A Bible in Greek · Codex Sinaiticus, 4th century', key='sin-open')),
    (15.12, AREA(['Bethlehem'], LEVANT, ((35.0, 32.0), 6), notes=[SEA_NOTE])),
    (19.85, IMG('nativity-1.jpg', 'Floor of the first Church of the Nativity, Bethlehem · 4th century', key='floor')),
    (24.74, IMG('mason-relief.jpg', 'Chisel and mallet · marble, Roman · 2nd century', fit=(0.95, 1.12, 0.5))),
    (32.95, QUOTECARD('I beg you, Jesus, give me back my health, so that I do not have to beg for food in shame.', 'The stonemason, as Jerome gives his words', bg=DARK, width=1250)),
    (40.44, IMG('testimonia.jpg', 'Hebrew writing · scroll from Qumran · 1st century BC', key='hebrew')),
    (45.7, NAME([('Nazoraeans', 0.6), ('Ebionites', 2.1)])),
    (49.28, IMG('quarry.jpg', 'An ancient quarry under Jerusalem · photographed 1898–1946', key='quarry')),
    (54.86, IMG('gold-glass.jpg', 'Torah ark, menorah and ram’s horn · Jewish gold glass, Rome · 300–350', fit=(0.95, 1.1, 0.5))),
    (65.3, IMG('cap-ark.jpg', 'Carving from the synagogue at Capernaum, Galilee · 4th–5th century', key='ark')),
    (69.58, AREA(['Jerusalem', 'Pella', 'Aleppo'], ((34.6, 33.9), 17), ((34.6, 33.8), 14.5), label_at={'Jerusalem': 0.4, 'Pella': 2.6, 'Aleppo': 5.0},
                 below=('Jerusalem',), notes=[('Palestine', (34.9, 31.3)), ('Syria', (38.4, 34.9)), ('the Jordan', (36.5, 32.05)), SEA_NOTE])),
    (77.5, IMG('pella.jpg', 'Pella, beyond the Jordan · where Epiphanius places Nazoraeans', key='pella')),
    (84.24, NAME([('Nazoraeans', 1.4)], sub='Acts 24:5')),
    (90.24, IMG('cap-capital.jpg', 'Carved capital · synagogue at Capernaum, Galilee · 4th–5th century', key='capital')),
    (95.92, NAME([('evyon', 1.0), ('poor', 2.8)], sub='a Hebrew word')),
    (100.42, IMG('dressed-wall.jpg', 'Cut stone wall · Mampsis, southern Palestine · Roman period', key='wall-stone')),
    (112.62, IMG('eusebius.jpg', 'Eusebius, who wrote of the Ebionites · copied in Syriac, 462', key='eusebius')),
    (123.42, AREA(['Salamis'], LEVANT, ((34.6, 34.4), 9), notes=[('Cyprus', (32.9, 34.75))])),
    (128.0, IMG('salamis-arches.jpg', SALAMIS, key='salamis')),
    (133.48, IMG('prutah.jpg', 'Small bronze coin of Judaea · 135–35 BC', fit=(1.0, 1.08, 0.5))),
    (143.66, NAME([('“the poor”', 0.8)], sub='their own account, which Epiphanius did not believe')),
    (148.0, IMG('salamis-columns.jpg', SALAMIS, key='salamis-2')),
    (153.32, IMG('dura-reader.jpg', 'A man reading a scroll · ' + DURA, fit=(1.0, 1.1, 0.4))),
    (162.2, QUOTECARD('No disciple is above his master.', 'A saying of Jesus, as the Ebionites used it', bg=DARK)),
    (165.96, IMG('salamis-church.jpg', SALAMIS, key='salamis-3')),
    (169.36, QUOTECARD('It is enough for the disciple to be like his master. Christ was circumcised. You be circumcised too.', 'Ebionites, as Epiphanius reports them', bg=DARK, width=1300)),
    (178.64, AREA(['Rome'], SPAN, ((22.0, 38.0), 28), notes=[('Mediterranean Sea', (19.0, 35.0))])),
    (183.44, IMG('chor-arches.jpg', 'Houses at Chorazin, Galilee · about 4th–5th century', key='houses')),
    (187.04, IMG('theodotos.jpg', 'A synagogue built “for the reading of the Law” · Jerusalem, 1st century', key='theodotos')),
    (195.02, IMG('david.jpg', 'Samuel anoints David · ' + DURA, key='david')),
    (205.6, NAME([('christs', 0.6), ('anointed ones', 1.8)], sub='Greek christos · Hebrew mashiach')),
    (210.2, IMG('arbel-valley.jpg', 'Valley at Arbel, Galilee · modern photograph', key='valley')),
    (216.65, IMG('sinaiticus-close.jpg', 'A Bible in Greek · Codex Sinaiticus, 4th century', key='sin-close')),
    (223.34, IMG('madaba-jordan.jpg', 'The river Jordan · mosaic map, Madaba · 6th century', key='madaba')),
    (227.6, IMG('jordan.jpg', 'The Jordan, above the Sea of Galilee · modern photograph', key='jordan')),
    (231.2, IMG('silver-dove.jpg', 'Silver dove from a church in Syria · 500–650', key='dove')),
    (236.94, QUOTECARD('You are my beloved Son … Today I have become your Father.', 'The Gospel that Epiphanius quotes', bg=DARK, width=1200)),
    (246.02, IMG('hula.jpg', 'Hula Valley, on the upper Jordan · modern photograph', key='hula')),
    (249.4, IMG('rabbula-canon.jpg', 'The birth of Christ · Rabbula Gospels · Syriac, dated 586', key='birth')),
    (255.14, IMG('rabbula-mary.jpg', 'Mary and the child · Rabbula Gospels · Syriac, dated 586', key='mary')),
    (267.4, IMG('jordan-low.jpg', 'The Jordan, near Jericho · modern photograph', key='jordan-low')),
    (277.34, QUOTECARD('My son, in all the prophets I was waiting for you, that you might come, and I might rest in you. For you are my rest. You are my firstborn Son, who reigns for ever.',
                       'The Spirit, in the Gospel that Jerome quotes', bg=DARK, width=1400)),
    (291.52, QUOTECARD('Just now my mother, the Holy Spirit, took me.', 'Jesus, in the Gospel that Jerome quotes', bg=DARK, width=1400)),
    (298.54, NAME([('ruach · feminine', 0.8), ('spiritus · masculine', 5.8), ('pneuma · neither', 7.8)], sub='spirit, in Hebrew, in Latin and in Greek')),
    (308.44, IMG('bethlehem.jpg', 'Bethlehem, the later town · photographed 1934', key='bethlehem')),
    (317.66, IMG('silver-dove.jpg', 'Silver dove from a church in Syria · 500–650', key='dove-2')),
    (322.62, IMG('testimonia.jpg', 'Hebrew writing · scroll from Qumran · 1st century BC', key='hebrew-2')),
    (328.74, IMG('theodotos.jpg', 'The word “synagogue” in Greek · Jerusalem, 1st century', key='synagogue')),
    (332.72, IMG('lamp.jpg', 'Clay lamp · 5th–6th century', key='lamp')),
    (336.38, IMG('sunrise.jpg', 'Sunrise on the Sea of Galilee · modern photograph', key='sunrise')),
    (339.96, IMG('chor-arches.jpg', 'Houses at Chorazin, Galilee · about 4th–5th century', key='houses-2')),
    (348.86, IMG('sinaiticus-open.jpg', 'A Bible in Greek · Codex Sinaiticus, 4th century', key='sin-open-2')),
    (357.48, QUOTECARD('I have come to put an end to the sacrifices, and if you do not stop sacrificing, the anger will not stop.', 'Jesus, in the Gospel that Epiphanius quotes', bg=DARK, width=1400)),
    (366.94, IMG('dura-niche.jpg', 'The Temple, and Abraham with Isaac · ' + DURA, key='niche')),
    (375.86, IMG('dura-wall.jpg', 'Stories from Scripture · ' + DURA, key='wall')),
    (389.74, IMG('dura-niche.jpg', 'Abraham, Isaac and the ram · ' + DURA, key='isaac')),
    (398.64, QUOTECARD('Why should I read what is in the Law, now that the gospel has come?', 'An Ebionite’s answer, as Epiphanius writes it', bg=DARK)),
    (403.94, IMG('dura-wall.jpg', 'Stories from Scripture · ' + DURA, key='wall-2')),
    (410.0, QUOTECARD('Christ revealed it to me.', 'An Ebionite’s answer, as Epiphanius writes it', bg=DARK)),
    (413.22, IMG('cap-door.jpg', 'Doorway · synagogue at Capernaum, Galilee · 4th–5th century', key='door')),
    (423.0, IMG('serjilla.jpg', 'Village of the time · Serjilla, northern Syria · modern photograph', key='serjilla')),
    (426.94, AREA(['Neapolis', 'Jerusalem'], LEVANT, ((35.0, 32.2), 6), label_at={'Neapolis': 3.0, 'Jerusalem': 0.4}, notes=[('Palestine', (34.85, 31.35)), ('Galilee', (35.25, 32.95))])),
    (433.38, IMG('nablus.jpg', 'Nablus, the later town on the site of Justin’s Neapolis · 1934–39', key='nablus')),
    (445.4, NAME([('Will he be saved?', 0.1)], sub='Trypho to Justin, as Justin wrote it')),
    (449.9, IMG('pella-2.jpg', 'Pella, beyond the Jordan · Roman and later ruins', key='pella-2')),
    (458.88, IMG('chor-door.jpg', 'Doorway, partly rebuilt · synagogue at Chorazin, Galilee · about 4th–5th century', key='chor-door')),
    (466.6, IMG('olive-press.jpg', 'Olive mill · Capernaum, Galilee', key='press')),
    (474.8, QUOTECARD('as with our own family, as brothers', 'Justin, about 160', bg=DARK)),
    (480.86, IMG('chor-columns.jpg', 'Synagogue at Chorazin, Galilee · about 4th–5th century', key='chor')),
    (491.58, IMG('p46.jpg', GALATIANS, key='p46')),
    (506.52, NAME([('A story told against Paul', 0.4)], sub='a slander, reported by Epiphanius')),
    (512.98, IMG('madaba-jerusalem.jpg', 'Jerusalem · mosaic map, Madaba · 6th century', key='jerusalem')),
    (518.6, IMG('cap-bench.jpg', BENCH, key='bench-2')),
    (532.62, IMG('nativity-3.jpg', 'Floor of the first Church of the Nativity, Bethlehem · 4th century', key='floor-2')),
    (538.7, IMG('bethlehem.jpg', 'Bethlehem, the later town · photographed 1934', key='bethlehem-2')),
    (547.4, AREA(['Cyrrhus', 'Aleppo'], LEVANT, ((36.6, 36.2), 6), label_at={'Cyrrhus': 1.6, 'Aleppo': 0.4}, below=('Aleppo',), notes=[('Syria', (37.6, 35.4))])),
    (551.7, IMG('cyrrhus.jpg', 'Cyrrhus, Syria, where the bishop Theodoret wrote', fit=(0.95, 1.02, 0.4))),
    (555.88, IMG('aleppo.jpg', 'Aleppo, where Nazoraeans are reported · a later citadel on the ancient hill', key='aleppo')),
    (562.36, IMG('isaiah-commentary.jpg', 'Isaiah explained in Hebrew · scroll from Qumran · before AD 68', fit=(0.95, 1.05, 0.4))),
    (578.02, IMG('sunrise.jpg', 'Sunrise on the Sea of Galilee · modern photograph', key='sunrise-2')),
    (589.32, AREA(['Capernaum'], ((35.0, 32.8), 6), ((35.2, 32.8), 3), label_at={'Capernaum': 5.5},
                  notes=[('Naphtali', (35.42, 33.08)), ('Zebulun', (35.2, 32.68)), ('Galilee', (35.3, 33.28)), ('Sea of Galilee', (36.0, 32.7))])),
    (599.4, IMG('arbel.jpg', 'Cliffs of Arbel, Galilee · modern photograph', key='arbel')),
    (612.86, IMG('p46.jpg', GALATIANS, key='p46-2')),
    (618.8, IMG('sunrise.jpg', 'Sunrise on the Sea of Galilee · modern photograph', key='sunrise-3')),
    (625.6, END),
], DURATION)
