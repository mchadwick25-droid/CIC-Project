import briefvideo as bv
from briefvideo import *

SERIES = 'The Praying Children of Silesia'
AUDIO = 'Sandbox/Brief-Videos/episodes/the-praying-children-of-silesia/audio/the-praying-children-of-silesia.mp3'
DURATION = 480.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(9, 25, 47.5, 54.5, 7200)
CITY.update({
    'Hirschberg': (15.73, 50.90), 'Breslau': (17.03, 51.11), 'Friedeberg': (15.38, 50.97), 'Sprottau': (15.54, 51.57),
    'Striegau': (16.34, 50.96), 'Landeshut': (16.03, 50.78), 'Prague': (14.42, 50.09), 'Berlin': (13.40, 52.52),
})
NOW = {'Hirschberg': 'now Jelenia Góra', 'Breslau': 'now Wrocław', 'Prague': ' ', 'Berlin': ' '}
NOW2 = {'Friedeberg': 'probably Mirsk', 'Sprottau': 'Szprotawa', 'Striegau': 'Strzegom', 'Landeshut': 'Kamienna Góra',
        'Hirschberg': ' ', 'Breslau': ' '}
DARK = (26, 24, 22)


def modern_base():
    """The shared base map, with today's borders and larger rivers drawn on it."""
    im = bv.basemap(); d = ImageDraw.Draw(im)
    lines = json.load(open(os.path.join(os.path.dirname(bv.PICTURES), 'map-lines.json')))
    for p in lines['rivers']:
        d.line([mxy(x, y) for x, y in p], fill=(84, 120, 136), width=5, joint='curve')
    for p in lines['borders']:
        d.line([mxy(x, y) for x, y in p], fill=(150, 134, 104), width=5, joint='curve')
    return im


bv._BASE = modern_base()


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


def P(name, cap, key):
    return IMG(name + '.jpg', cap, key=key)


T1708 = 'Praying children in a circle · title page of a booklet of 1708'
PAGE = 'A booklet of 1708, printed in London'
CHURCH = 'The Church of Grace at Hirschberg, built 1709–1718, now the Holy Cross church · modern photograph'

timeline([
    (0.0, OPENING(P('dreisteine-snow', '', 'snow-1'), 'The Praying Children of Silesia', '1707 to 1709')),
    (3.84, P('dreisteine-1829', 'High rocks in the mountains near Hirschberg · the Dreisteine, 1829 · not the rock in the story', 'rocks')),
    (8.6, P('forest-road', 'Forest in these mountains · modern photograph', 'forest')),
    (12.02, P('lantern-2', 'Copper lantern · 17th century', 'lantern-2')),
    (17.64, P('rock-winter', 'Rocks in these mountains in winter · modern photograph', 'rock')),
    (22.32, PLACES(['Hirschberg', 'Breslau'], (((16.6, 51.3), 15), ((16.4, 51.2), 9.5)), label_at={'Hirschberg': 0.6, 'Breslau': 0.9}, now=NOW,
                   notes=[('Poland', (19.0, 52.1)), ('Germany', (13.2, 51.6)), ('Czechia', (14.9, 49.75)), ('Oder', (15.0, 52.3)), ('Silesia', (17.0, 50.75))])),
    (28.0, P('map-1710', 'The principalities of Silesia · map by Petrus Schenk, 1710', 'map1710')),
    (31.74, P('map-jauer', 'The principality of Jauer, with Hirschberg · map of 1736', 'jauer')),
    (42.3, P('peace-church-outside', 'The Church of Peace at Schweidnitz, one of three the Lutherans were allowed · 1657 · modern photograph', 'peace-out')),
    (46.2, P('valley-1842', 'The mountains near Hirschberg · 1842', 'valley')),
    (53.0, P('mountains-snow', 'Later painting · the same mountains under snow · František Kaván (1866–1941)', 'kavan')),
    (60.4, P('forest-road', 'Forest in these mountains · modern photograph', 'forest-2')),
    (68.84, NAME([('Buschprediger', 0)], sub='bush preachers')),
    (74.18, P('mountains-1752', 'The mountains near Hirschberg · F. B. Werner, 1752', 'werner-m')),
    (83.5, P('dreisteine-1829', 'High rocks in the mountains near Hirschberg · 1829', 'rocks-2')),
    (91.08, P('charles-1707', 'Charles XII, king of Sweden · painted in 1707 at Altranstädt, where the treaty was made', 'charles')),
    (95.4, P('joseph', 'The emperor Joseph I · print, about 1690–1713', 'joseph')),
    (98.16, P('map-1710', 'The principalities of Silesia · 1710', 'map1710-2')),
    (101.68, P('hirschberg-1750', 'Hirschberg · print, about 1750', 'hb1750')),
    (107.04, P('house-prayer', 'A family at prayer at home · Dutch print, 1675', 'house')),
    (112.86, P('soldiers', 'Later imagining · Swedish soldiers of Charles XII · Emil Åberg', 'soldiers')),
    (119.1, P('title-page', T1708, 'circles')),
    (124.38, P('hirschberg-1747', 'Hirschberg, with “Bleiche”, bleaching ground, by the river · F. B. Werner, 1747', 'bleiche')),
    (131.4, P('map-jauer', 'Linen laid out to whiten · from the map of the principality of Jauer, 1736', 'linen')),
    (135.0, P('title-page', 'Children praying, and people looking on · 1708', 'onlookers')),
    (139.64, IMG('bleachfield.jpg', 'A bleaching ground and its houses · German print, 1695', fit=(1.0, 1.05, 0.42))),
    (144.8, P('title-page', 'The leader in the middle of the circle · 1708', 'leader-l')),
    (150.4, P('psalm', 'Psalm 5 in Luther’s Bible · 1545', 'psalm')),
    (156.1, P('title-page', T1708, 'circle-r')),
    (161.9, P('taler', 'The emperor Joseph I · silver coin, 1705', 'taler')),
    (164.6, P('peace-hymn', '“Grant us peace”, Luther’s hymn · hymnal printed at Hirschberg, 1755', 'peace')),
    (170.24, PLACES(['Hirschberg', 'Breslau', 'Friedeberg', 'Striegau', 'Landeshut', 'Sprottau'], (((16.4, 51.2), 8), ((16.2, 51.15), 4.3)), now=NOW2, below=('Landeshut', 'Friedeberg'),
                    label_at={'Hirschberg': 0, 'Breslau': 0.4, 'Sprottau': 0.8, 'Friedeberg': 1.2, 'Landeshut': 1.6, 'Striegau': 2.0})),
    (175.5, P('title-page', 'Two circles · 1708', 'circles-2')),
    (181.2, P('title-page', 'A leader in the middle · 1708', 'leader-r')),
    (185.34, P('guenther', 'Johann Christian Günther · from an edition of his poems, 1764', 'guenther')),
    (193.18, P('guenther-poem', 'Günther’s lines on the praying children · later printing', 'poem')),
    (201.0, P('guenther-poem', 'Günther’s lines on the praying children · later printing', 'poem-2')),
    (204.22, P('london-title', PAGE, 'london')),
    (208.3, P('london-1', PAGE, 'account')),
    (214.76, P('london-12', 'The letter · ' + PAGE[0].lower() + PAGE[1:], 'p12-lantern')),
    (218.7, P('lantern-2', 'Copper lantern · 17th century', 'lantern-3')),
    (220.58, P('london-12', 'The letter · ' + PAGE[0].lower() + PAGE[1:], 'p12-bench')),
    (227.56, P('hirschberg-1747', 'A walled town of Silesia · Hirschberg, 1747', 'wall')),
    (233.74, P('tankard', 'Tankard with a pewter lid · Austrian, 1694', 'tankard')),
    (240.1, P('title-page', 'Praying children, and people looking on · 1708', 'crowd-r')),
    (248.34, P('title-page', 'The eye of God above the church and the children · 1708', 'eye')),
    (254.7, P('title-page', 'The leader in the middle of the circle · 1708', 'leader-l2')),
    (259.96, P('rock-winter', 'Rocks in the mountains near Hirschberg · modern photograph', 'rock-2')),
    (266.58, P('hirschberg-1747', 'Hirschberg, with its town hall in the square · 1747', 'hall')),
    (275.6, P('hirschberg-1750', 'Hirschberg · print, about 1750', 'hb1750-2')),
    (283.6, CARD('We are doing nothing but praying and singing.', 'The children, in a letter from Hirschberg')),
    (287.14, P('london-7', 'Their answer · ' + PAGE[0].lower() + PAGE[1:], 'p7')),
    (293.12, CARD('Why should we be punished for praying to God, to move the emperor’s heart to give us back our churches?', 'The children, in a letter from Hirschberg', width=1300)),
    (299.64, P('friedeberg', 'Friedeberg · print, 1819', 'friede')),
    (309.06, P('title-page', 'Children on their knees · 1708', 'kneel')),
    (316.42, P('breslau-oder', 'Breslau · F. B. Werner, about 1760', 'oder')),
    (320.0, P('title-page', 'The city of Breslau, with praying children outside it · 1708', 'city')),
    (327.22, P('st-elisabeth', 'St Elisabeth’s, the chief Lutheran church of Breslau · after F. B. Werner, 18th century', 'elis')),
    (333.0, P('breslau-1740s', 'Breslau · F. B. Werner, 1740s', 'plan')),
    (338.4, P('london-16', 'Their question · ' + PAGE[0].lower() + PAGE[1:], 'p16')),
    (341.64, P('marbles', 'Children playing marbles · Dutch print, 1712', 'marbles')),
    (345.12, P('pulpit', 'A Lutheran church in Silesia · inside the Church of Grace at Hirschberg, before 1915', 'pulpit')),
    (353.2, IMG('scharff.jpg', 'Gottfried Balthasar Scharff · print, 18th century', fit=(1.0, 1.05, 0.4))),
    (358.0, P('scharff-title', 'His forty pages · “The New Devotion of Praying Children in Silesia”, 1708', 'stitle')),
    (363.58, P('title-page', T1708, 'circles-3')),
    (370.16, P('house-prayer', 'A family at prayer at home · Dutch print, 1675', 'house-2')),
    (376.26, P('st-elisabeth', 'St Elisabeth’s, the chief Lutheran church of Breslau · 18th century', 'elis-2')),
    (381.06, P('title-page', 'The emperor Joseph I and Charles XII of Sweden · 1708', 'kings')),
    (391.0, P('scharff-last', 'Scharff’s last page · 1708', 'last')),
    (395.2, CARD('Become in your houses what these children are in the streets. If not, these children of yours will be your judges on the last day.', 'Gottfried Balthasar Scharff, 1708', width=1300)),
    (404.56, P('mountains-snow', 'Later painting · the mountains near Hirschberg · František Kaván', 'kavan-2')),
    (408.14, P('title-page', 'The emperor Joseph I and Charles XII of Sweden · 1708', 'kings-2')),
    (416.64, P('grace-church-werner', 'The Church of Grace at Hirschberg · F. B. Werner, 18th century', 'gk')),
    (422.56, NAME([('Gnadenkirchen', 0), ('churches of grace', 1.6)])),
    (426.72, P('joseph', 'The emperor Joseph I · print, about 1690–1713', 'joseph-2')),
    (429.82, P('taler', 'Silver coin of the emperor Joseph I · 1705', 'taler-2')),
    (436.46, P('hirschberg-1747', 'The church on its ground outside the town · F. B. Werner, 1747', 'field')),
    (445.2, P('taler-eagle', 'The emperor’s eagle, on his silver coin · 1705', 'eagle')),
    (449.32, P('gloria-hymn', '“To God alone on high be glory” · hymnal printed at Hirschberg, 1755', 'gloria')),
    (454.6, P('hirschberg-1750', 'The church outside the town · print, about 1750', 'hb-church')),
    (459.6, IMG('scharff.jpg', 'Gottfried Balthasar Scharff · print, 18th century', fit=(1.05, 1.1, 0.4))),
    (462.3, P('font', 'The font · ' + CHURCH[0].lower() + CHURCH[1:], 'font')),
    (466.6, P('ascension', 'The Ascension · ceiling of ' + CHURCH[0].lower() + CHURCH[1:], 'heaven')),
    (474.2, END),
], DURATION)
