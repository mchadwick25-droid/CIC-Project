import briefvideo as bv
from briefvideo import *

SERIES = 'The Stone in China'
AUDIO = 'Sandbox/Brief-Videos/episodes/the-stone-in-china/audio/the-stone-in-china.mp3'
DURATION = 507.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(24, 146, -8, 62, 14000)
bv.RIVERS = False
_LAND_ONLY = bv.basemap
_RIVERS = json.load(open(os.path.join(HERE, 'episodes', 'the-stone-in-china', 'rivers.json')))


def _with_rivers():
    """The land, with this region's rivers from the episode's own file."""
    im = _LAND_ONLY()
    d = ImageDraw.Draw(im)
    for line in _RIVERS:
        d.line([bv.mxy(x, y) for x, y in line], fill=RIVER, width=5, joint='curve')
    return im


bv.basemap = _with_rivers
CITY.update({'Chang’an': (108.94, 34.26), 'Luoyang': (112.45, 34.62), 'Seleucia-Ctesiphon': (44.58, 33.09),
             'Balkh': (66.9, 36.76), 'Lingwu': (106.34, 38.1), 'Cranganore': (76.2, 10.22)})
NOW = {'Chang’an': 'now Xi’an, China', 'Luoyang': 'in China', 'Seleucia-Ctesiphon': 'near Baghdad, Iraq',
       'Balkh': 'in northern Afghanistan', 'Lingwu': 'in Ningxia, China', 'Cranganore': 'now Kodungallur, India'}
DARK = (26, 24, 22)
RUB = 'Rubbing of the stone · printed in 1895'
WIDE = ((78, 31.5), 78)


def AREA(names, end, start=WIDE, **more):
    return PLACES(names, (start, end), now=NOW, **more)


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


def C(col, first, last, at=0.6, rows=7):
    """Characters first to last of a column, counted from the right, in a rubbing of four columns."""
    return (1 - col / 4 + 0.005, (first - 1) / rows, 1 - (col - 1) / 4 - 0.005, last / rows, at)


def _rubbing(name, marks, tl, dur, high, x, y):
    """The rubbing, dimmed, with the marked characters coming up to full light."""
    src = img(name); z = 1 + 0.02 * ease(tl / max(dur, 1)); h = int(high * z); w = int(src.width * h / src.height)
    pic = src.resize((w, h), Image.LANCZOS)
    dim = Image.blend(pic, Image.new('RGB', pic.size, (12, 13, 12)), 0.62 * ease((tl - 0.3) / 0.8))
    for x0, y0, x1, y1, at in marks:
        a = ease((tl - at) / 0.7)
        if a > 0:
            box = [int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)]
            m = Image.new('L', pic.size, 0); ImageDraw.Draw(m).rounded_rectangle(box, 12, fill=int(255 * a))
            warm = Image.composite(Image.blend(pic, Image.new('RGB', pic.size, (255, 196, 92)), 0.16), pic, Image.new('L', pic.size, 255))
            dim = Image.composite(warm, dim, m.filter(ImageFilter.GaussianBlur(9)))
    return dim, (int(x - w / 2), int(y - h / 2))


def STONE(name, marks, lines, sub='', cap=RUB, high=960):
    """The stone's own characters beside their English. lines: (text, seconds when it appears)."""
    def fn(tl, dur):
        fr = Image.new('RGB', (W, H), DARK); pic, at = _rubbing(name, marks, tl, dur, high, W - 400, H / 2)
        fr.paste(pic, at); out = []; rows = []
        for text, t in lines:
            rows += [(l, t) for l in wrap(text, FQ, 1050)]
        y0 = H / 2 - (len(rows) - 1) * 42 - (24 if sub else 0)
        for i, (l, t) in enumerate(rows):
            a = min(ease((tl - t) / 0.8), ease((dur - tl - 0.3) / 0.8))
            if a > 0:
                out.append((640, y0 + i * 84, l, FQ, (242, 236, 222, int(255 * a)), 'mm'))
        fr = text_layer(fr, out, 1.0)
        if sub:
            fr = text_layer(fr, [(640, y0 + len(rows) * 84 + 6, sub, FQS, (200, 196, 184), 'mm')],
                            min(ease((tl - 0.8) / 0.8), ease((dur - tl - 0.3) / 0.8)))
        a = min(ease((tl - 1.0) / 0.8), ease((dur - tl - 0.6) / 0.8))
        return text_layer(fr, [(70, H - 60, cap, FCAP, (244, 240, 232, 225), 'ls')], a)
    return fn


def GIVEN(tl, dur):
    """What was done each year for the hungry, the cold, the sick and the dead."""
    fr = Image.new('RGB', (W, H), DARK)
    a68, p68 = _rubbing('stone-68.jpg', [C(4, 4, 7, 0.2)], tl, dur, 900, W - 300, H / 2)
    a67, p67 = _rubbing('stone-67.jpg', [C(1, 1, 2, 0.6), C(1, 3, 7, 2.5), C(2, 1, 1, 3.2), C(2, 2, 7, 4.5), C(3, 1, 6, 7.0)], tl, dur, 900, W - 850, H / 2)
    fr.paste(a68, p68); fr.paste(a67, p67); out = []
    for i, (l, t) in enumerate((('The hungry', 0.1), ('The cold', 2.4), ('The sick', 4.4), ('The dead', 6.9))):
        a = min(ease((tl - t) / 0.7), ease((dur - tl - 0.3) / 0.8))
        if a > 0:
            out.append((400, H / 2 - 165 + i * 110, l, FNAME, (242, 236, 222, int(255 * a)), 'mm'))
    a = min(ease((tl - 1.0) / 0.8), ease((dur - tl - 0.6) / 0.8))
    return text_layer(text_layer(fr, out, 1.0), [(70, H - 60, RUB, FCAP, (244, 240, 232, 225), 'ls')], a)


FIVE = [('John', 'Yaolun', 3.62, (0.01, 0.189, 0.17, 0.427), (0.18, 0.287, 0.38, 0.506)),
        ('Isaac', 'Rijin', 4.54, (0.38, 0.055, 0.51, 0.323), (0.37, 0.762, 0.52, 0.976)),
        ('Joel', 'Yaoyue', 5.26, (0.52, 0.061, 0.635, 0.274), (0.51, 0.762, 0.66, 0.976)),
        ('Michael', 'Guangqing', 6.0, (0.655, 0.049, 0.785, 0.274), (0.655, 0.732, 0.815, 0.963)),
        ('George', 'Heji', 6.7, (0.82, 0.049, 0.945, 0.378), (0.82, 0.762, 0.995, 0.976))]


def NAMES(tl, dur):
    """The five names, each lit as it is spoken; then the names they had in China."""
    fr = Image.new('RGB', (W, H), DARK)
    marks = [(*s, at) for _, _, at, s, _ in FIVE] + [(*c, 7.6 + 0.45 * i) for i, (*_, c) in enumerate(FIVE)]
    pic, at = _rubbing('stone-names.jpg', marks, tl, dur, 980, W - 480, H / 2 - 10)
    fr.paste(pic, at); out = []
    for i, (n, china, t, *_) in enumerate(FIVE):
        y = H / 2 - 240 + i * 120; end = ease((dur - tl - 0.3) / 0.8)
        for x, txt, f, col, t0, anchor in ((470, n, FNAME, (242, 236, 222), t, 'rm'), (560, china, FNAME, (236, 184, 100), 7.6 + 0.45 * i, 'lm')):
            a = min(ease((tl - t0) / 0.6), end)
            if a > 0:
                out.append((x, y, txt, f, col + (int(255 * a),), anchor))
    a = min(ease((tl - 0.8) / 0.8), ease((dur - tl - 0.6) / 0.8))
    return text_layer(text_layer(fr, out, 1.0), [(70, H - 60, 'The left edge of the stone, first row · rubbing printed in 1895', FCAP, (244, 240, 232, 225), 'ls')], a)


timeline([
    (0.0, OPENING(IMG('stone-head.jpg', '', key='head-title'), 'The Stone in China', 'Christians in the Tang capital, 781')),
    (6.5, STONE('stone-119.jpg', [C(3, 7, 7, 1.6), C(4, 3, 3, 1.6)], [('Jingjing', 1.6)], 'the writer’s name')),
    (9.6, STONE('stone-118.jpg', [(.49, .115, .65, .275, 1.2)], [('Adam', 2.6)], 'his name in Syriac')),
    (13.76, IMG('pagoda.jpg', 'A pagoda of the Tang city, Chang’an · Buddhist · about 707 · modern photograph', key='pagoda')),
    (18.2, AREA(['Seleucia-Ctesiphon', 'Chang’an'], ((80, 32), 86), start=((80, 32), 90), label_at={'Seleucia-Ctesiphon': 0.6, 'Chang’an': 0.6},
                line=('Seleucia-Ctesiphon', 'Chang’an', 1.6))),
    (25.1, IMG('stone-1890s.jpg', 'The stone, in the open near Xi’an · photograph printed in 1895', fit=(1.0, 1.05, 0.5))),
    (29.5, IMG('cross.jpg', 'The cross at the top · rubbing printed in 1902', key='cross')),
    (31.6, IMG('face-rubbing.jpg', 'The face of the stone · rubbing printed in 1902', key='face')),
    (33.6, IMG('stone-31.jpg', 'Names on an edge of the stone, in Syriac and Chinese · rubbing printed in 1895', key='edge')),
    (39.34, STONE('stone-117.jpg', [C(4, 3, 5, 4.9)], [('“our Three in One”', 4.9)])),
    (46.2, IMG('mountains.jpg', 'Mount Hua, east of Xi’an · modern photograph', key='mountains')),
    (49.3, STONE('stone-114.jpg', [C(1, 5, 7, 0.4), C(2, 1, 5, 0.4), C(3, 1, 4, 3.4)], [('free of craving', 0.9)])),
    (54.7, IMG('mountains-dawn.jpg', 'First light from Mount Hua, east of Xi’an · modern photograph', key='dawn')),
    (57.0, IMG('dunhuang-figure.jpg', 'A Christian figure · silk painting, Dunhuang · 9th century', key='figure')),
    (61.6, STONE('stone-110.jpg', [C(3, 3, 6, 0.3), C(4, 3, 7, 2.6)], [('A virgin gave birth to him', 0.3), ('a bright star', 3.4)])),
    (67.6, STONE('stone-110.jpg', [C(1, 2, 4, 1.4)], [('Mishihe', 6.6)], 'the Syriac word for Messiah, in Chinese characters')),
    (75.9, STONE('stone-107.jpg', [C(1, 1, 7, 1.4)], [('“hung up a luminous sun, to storm the halls of darkness”', 1.4)])),
    (81.5, STONE('stone-108.jpg', [C(4, 4, 7, 0.5)], [('He opened life,', 0.3), ('and ended death.', 1.7)])),
    (84.6, STONE('stone-107.jpg', [C(3, 1, 7, 0.4)], [('“He rowed the boat of mercy up to the palace of light”', 0.4)])),
    (88.9, IMG('boat.jpg', 'Men ferrying a statue of the Buddha · Buddhist wall painting, Dunhuang · Tang', key='boat')),
    (95.8, IMG('stone-1900s.jpg', 'The stone, in Xi’an · photographed about 1908', fit=(1.0, 1.05, 0.5))),
    (99.0, STONE('stone-106.jpg', [C(1, 5, 7, 0.4), C(2, 1, 1, 0.4)], [('at noon he rose to heaven', 0.4)])),
    (101.9, IMG('cross.jpg', 'The cross at the top of the stone · rubbing printed in 1902', key='cross-2')),
    (106.5, STONE('stone-106.jpg', [C(4, 1, 3, 0.3)], [('Water and the Spirit', 0.3)])),
    (110.9, IMG('qocho.jpg', 'Christian wall painting, Qocho, Central Asia · 7th–8th century · often read as Palm Sunday', key='qocho')),
    (117.4, STONE('stone-103.jpg', [C(3, 3, 6, 0.3)], [('Seven times a day', 0.3)])),
    (122.2, STONE('stone-104.jpg', [C(3, 1, 4, 0.3), C(3, 5, 7, 2.5), C(4, 3, 6, 5.6)],
                  [('They kept no slaves,', 0.2), ('no difference between high and low,', 2.5), ('and did not store up wealth', 5.6)])),
    (131.9, IMG('daoist-scripture.jpg', 'A Daoist scripture · attributed to Zhong Shaojing, China · about 738', key='daoist')),
    (137.9, STONE('stone-102.jpg', [C(1, 5, 7, 0.4), C(2, 1, 5, 0.4)], [('“The true and constant Way is wonderful, and hard to name”', 0.4)])),
    (144.6, STONE('stone-102.jpg', [C(3, 5, 6, 3.0)], [('Jingjiao', 3.2)], 'the Luminous Teaching')),
    (150.7, IMG('dunes.jpg', 'Desert near Dunhuang, on the road to China from the west · modern photograph', key='dunes')),
    (155.0, STONE('stone-97.jpg', [C(2, 5, 7, 0.6)], [('Aluoben', 1.9)])),
    (158.45, IMG('envoys.jpg', 'Officials with foreign envoys · tomb painting near Chang’an · about 706–711', key='envoys')),
    (161.4, IMG('fang-base.jpg', 'Made for Fang Xuanling, the minister the stone names · base for a statue of the Buddha · 647', key='fang')),
    (164.9, IMG('sutra.jpg', 'A Buddhist scripture in Chinese · about 700', key='sutra')),
    (167.9, STONE('stone-98.jpg', [C(3, 5, 7, 4.5), C(4, 1, 1, 4.5)], [('“The Way has no constant name”', 4.5)], 'the decree of 638, as the stone also gives it')),
    (176.1, STONE('stone-96.jpg', [C(3, 5, 7, 0.4), C(4, 1, 1, 0.4), C(4, 2, 5, 4.2)], [('“helps all creatures and benefits people”', 0.4)], 'the decree of 638, as the stone also gives it')),
    (182.9, STONE('stone-95.jpg', [C(2, 1, 5, 0.3), C(2, 6, 7, 2.0), C(3, 1, 3, 2.0)], [('a monastery built,', 0.4), ('for twenty-one monks', 1.8)])),
    (186.5, IMG('longmen-buddha.jpg', 'The Buddha of the Fengxian cave · Longmen, near Luoyang · about 675', key='longmen')),
    (190.4, IMG('night-shining-white.jpg', 'A horse of this emperor, Xuanzong · attributed to Han Gan · about 750', key='horse')),
    (197.5, STONE('stone-82.jpg', [C(1, 1, 7, 0.4)], [('the words for', 0.4), ('their monastery’s name board', 0.4)])),
    (202.2, STONE('stone-102.jpg', [C(4, 1, 7, 0.4)], [('Without a wise ruler,', 0.4), ('the Way does not spread', 3.3)])),
    (207.3, IMG('stone-official.jpg', 'Stone official on the road to an emperor’s tomb · Qianling, near Xi’an · about 684–706', key='official')),
    (210.7, IMG('daming.jpg', 'Remains of a palace of the Tang emperors, Chang’an · modern photograph', key='daming')),
    (215.8, IMG('riders.jpg', 'Riders at a hunt · tomb painting near Chang’an · about 706–711', key='riders')),
    (220.9, IMG('mountains-mist.jpg', 'Mountains east of Xi’an · modern photograph', key='mist')),
    (224.7, IMG('xuanzong-flight.jpg', 'Later imagining · The emperor Xuanzong’s flight · silk painting, mid-12th century', key='flight')),
    (230.6, IMG('border-gate.jpg', 'Gateway on the eastern border of Shaanxi · photographed in 1908–09', key='gate')),
    (236.4, AREA(['Chang’an', 'Lingwu'], ((108, 36), 17), start=((108, 35.5), 26), label_at={'Chang’an': 0.2, 'Lingwu': 1.0}, below=('Chang’an',),
                 notes=[('Yellow River', (111.9, 38.9))])),
    (244.7, STONE('stone-73.jpg', [C(3, 3, 5, 1.5)], [('Yisi', 1.7), ('“our great benefactor”', 2.9)])),
    (249.2, IMG('civil-official.jpg', 'A civil official · tomb figure, China · 7th–8th century', key='civil')),
    (254.1, STONE('stone-73.jpg', [C(2, 6, 7, 0.2), C(3, 1, 2, 0.2)], [('a purple robe', 0.2)])),
    (257.0, STONE('stone-70.jpg', [C(2, 5, 7, 1.2), C(3, 1, 1, 1.2), C(3, 2, 5, 4.0)], [('“claws and teeth”', 1.4), ('“the eyes and ears of the army”', 4.0)])),
    (263.6, IMG('horse.jpg', 'Horse · tomb figure, China · late 7th–8th century', key='tang-horse')),
    (269.2, IMG('silver-cup.jpg', 'Silver cup · Sogdia, Central Asia · 6th century', key='cup')),
    (273.3, IMG('foguang-eaves.jpg', 'Eaves of a Buddhist temple hall · Foguang Temple, Shanxi · 857', key='eaves')),
    (275.5, STONE('stone-68.jpg', [C(2, 3, 7, 0.6), C(3, 1, 2, 0.6), C(3, 3, 7, 3.0), C(4, 2, 3, 4.6)], [('the monks of four monasteries,', 1.0), ('for fifty days', 4.6)])),
    (281.2, GIVEN),
    (290.8, STONE('stone-67.jpg', [C(3, 7, 7, 0.6), C(4, 1, 3, 0.6), C(4, 4, 7, 3.6)], [('no one had heard of such goodness', 3.6)])),
    (296.5, STONE('stone-66.jpg', [C(1, 5, 7, 0.2), C(2, 1, 1, 0.2), C(2, 2, 7, 3.9), C(3, 1, 2, 6.2)],
                  [('“Now we see this man.”', 0.2), ('“We wish to carve a great stone, to make these splendid deeds known.”', 3.9)])),
    (305.4, IMG('face-rubbing.jpg', 'The face of the stone · rubbing printed in 1902', key='hymn')),
    (309.4, IMG('stone-foot.jpg', 'The foot of the stone, in Syriac · Beilin Museum, Xi’an · modern photograph', key='foot')),
    (313.9, STONE('stone-51.jpg', [(.24, .46, .36, .74, 0.3)], [('Yazdbuzid', 0.3)], 'his name in Syriac')),
    (315.8, AREA(['Balkh', 'Chang’an'], ((90, 34), 62), start=((90, 34), 66), label_at={'Balkh': 0.0, 'Chang’an': 0.0}, line=('Balkh', 'Chang’an', 0.8))),
    (319.9, IMG('wakhan.jpg', 'The Wakhan valley, on a road east from Balkh · modern photograph', key='wakhan')),
    (324.2, IMG('kircher-syriac.jpg', 'The Syriac at the foot of the stone · copied and printed in Amsterdam, 1667', key='kircher')),
    (332.4, IMG('sutra.jpg', 'A Buddhist scripture in Chinese · about 700', key='sutra-2')),
    (342.7, IMG('silk-pearls.jpg', 'Silk with a ring of pearls · Central Asia · 7th–9th century', key='silk')),
    (350.7, NAME([('A Buddhist record', 0)], sub='a catalog of scriptures, finished in 800')),
    (357.5, IMG('longmen-buddhas.jpg', 'A wall of carved Buddhas · Longmen, near Luoyang', key='buddhas')),
    (361.5, STONE('stone-110.jpg', [C(1, 2, 4, 1.8)], [('Mishihe', 2.0)])),
    (367.5, AREA(['Chang’an', 'Luoyang'], ((110.8, 34.4), 11), start=((110.8, 34.4), 14), label_at={'Chang’an': 0, 'Luoyang': 1.6}, below=('Chang’an', 'Luoyang'))),
    (371.0, IMG('yi-river.jpg', 'The Yi River, near Luoyang · modern photograph', key='yi')),
    (374.9, IMG('woman.jpg', 'A woman of the Tang court · tomb figure, north China · mid-8th century', key='woman')),
    (378.8, IMG('pillar.jpg', 'The pillar at Luoyang · rubbing · 9th century', key='pillar')),
    (381.7, CARD('May the luminous sun hang always, shining bright in the halls of darkness.', 'The pillar at Luoyang, carved for his mother')),
    (388.8, IMG('foguang.jpg', 'A Buddhist temple hall · Foguang Temple, Shanxi · built again in 857', key='foguang')),
    (397.1, NAME([('When one man does not plough,', 0.1), ('someone goes hungry.', 3.4)], sub='from the decree of 845')),
    (405.7, IMG('foguang-eaves.jpg', 'Foguang Temple, pulled down in 845 and built again in 857', key='eaves-2')),
    (415.5, IMG('camel-merchant.jpg', 'Foreign merchant on a camel · tomb figure, China · Tang', key='foreign')),
    (423.2, CARD('not mix with the customs of China', 'The decree of 845')),
    (427.9, IMG('qocho.jpg', 'Christian wall painting, Qocho, Central Asia · 7th–8th century', key='believers')),
    (432.7, IMG('china-map-1655.jpg', 'Map of China · printed in London, 1655', key='map1655')),
    (437.6, IMG('stone-1890s.jpg', 'The stone, in the open near Xi’an · photograph printed in 1895', key='stone-field')),
    (446.5, STONE('stone-50.jpg', [(0, 0, 1, 1, 1.6)], [('the other letters', 2.4)], cap='Syriac, at the foot of the stone · rubbing printed in 1895')),
    (450.6, IMG('li-map.jpg', 'World map by Matteo Ricci, with a preface by Li Zhizao · Beijing, 1602', key='li-map')),
    (456.2, IMG('li-name.jpg', 'Li Zhizao’s preface to the map, signed with his name at the left', key='li-name')),
    (463.1, CARD('Who would have known that nine hundred and ninety years ago this teaching had already long been spreading?', 'Li Zhizao, 1625', width=1300)),
    (470.8, IMG('semedo.jpg', 'Alvaro Semedo · printed in London, 1655', key='semedo')),
    (476.3, AREA(['Cranganore', 'Chang’an'], ((95, 21), 74), start=((95, 21), 77), label_at={'Cranganore': 0.8, 'Chang’an': 0.0})),
    (483.7, IMG('kircher-syriac.jpg', 'The Syriac at the foot of the stone · printed in Amsterdam, 1667', key='kircher-2')),
    (488.5, NAMES),
    (501.0, END),
], DURATION)
