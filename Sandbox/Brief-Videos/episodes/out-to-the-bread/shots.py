import briefvideo as bv
from briefvideo import *

SERIES = 'Out to the Bread'
AUDIO = 'Sandbox/Brief-Videos/episodes/out-to-the-bread/audio/out-to-the-bread.mp3'
DURATION = 575.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(5, 33, 38, 51, 9000)
bv.RIVERS = False
_LAND_ONLY = bv.basemap
_RIVERS = json.load(open(os.path.join(HERE, 'episodes', 'out-to-the-bread', 'rivers.json')))


def _with_rivers():
    """The land, with this region's rivers from the episode's own file."""
    im = _LAND_ONLY()
    d = ImageDraw.Draw(im)
    for line in _RIVERS:
        d.line([bv.mxy(x, y) for x, y in line], fill=RIVER, width=5, joint='curve')
    return im


bv.basemap = _with_rivers
CITY.update({'Poetovio': (15.87, 46.42), 'Cibalae': (18.80, 45.29), 'Sirmium': (19.61, 44.97), 'Aquileia': (13.37, 45.77)})
NOW = {'Poetovio': 'now Ptuj, Slovenia', 'Cibalae': 'now Vinkovci, Croatia', 'Sirmium': 'now Sremska Mitrovica, Serbia', 'Aquileia': 'in Italy'}
DANUBE, DRAVA, SAVA = ('Danube', (19.55, 46.75)), ('Drava', (17.35, 46.3)), ('Sava', (17.3, 44.85))
WIDE = ((17.6, 45.4), 21)
DARK = (26, 24, 22)
PECS = 'Sopianae, another town of the region, now Pécs, Hungary · 4th century'
AQ = 'church floor, Aquileia, Italy · early 4th century'
PALACE = 'Sirmium · remains of the Roman palace area · modern photograph'
VPAGE = 'Victorinus’s Latin · printed in 1916'


def AREA(names, end, start=WIDE, **more):
    return PLACES(names, (start, end), now=NOW, **more)


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


def COURT(card, key='wall'):
    """Words of a hearing over a darkened painted wall."""
    def fn(tl, dur):
        fr = card(tl, dur)
        back = frames_kb(img('muses-wall.jpg'), KEYS[key], min(max(tl, 0) / max(dur, 8), 1))
        back = Image.blend(back, Image.new('RGB', (W, H), (12, 11, 10)), 0.7)
        ink = fr.convert('L').point(lambda v: max(0, min(255, int((v - 34) * 1.35))))
        return Image.composite(fr, back, ink)
    return fn


timeline([
    (0.0, OPENING(IMG('loaves.jpg', '', key='loaves'), 'Out to the Bread', 'The Latin Christians of the middle Danube, about 250 to 400')),
    (5.75, IMG('drava.jpg', 'The river Drava, in Croatia · modern photograph', key='drava')),
    (9.6, CARD('Because of the passion of the Lord Jesus Christ, we keep either a statio to God or a fast.', 'The bishop of Poetovio, on Friday')),
    (18.7, IMG('sundial.jpg', 'Roman sundial, carried by Atlas · Sirmium', fit=(1.0, 1.08, 0.5))),
    (24.8, IMG('page-bread.jpg', f'“…ad panem exeamus” · {VPAGE}', key='page-bread')),
    (28.2, CARD('…so that on the Lord’s day we may go out to the bread with thanksgiving.', 'The bishop of Poetovio')),
    (33.4, NAME([('Victorinus', 0)], sub='bishop of Poetovio')),
    (36.0, IMG('ptuj-1681.jpg', 'Ptuj, the later town on the site of Poetovio, and the Drava · print, 1681', key='ptuj')),
    (40.1, AREA(['Poetovio', 'Cibalae', 'Sirmium'], ((17.8, 45.7), 12), label_at={'Poetovio': 0, 'Cibalae': 0.9, 'Sirmium': 1.7}, below=('Sirmium',),
                notes=[DANUBE, DRAVA, SAVA, ('Italy', (12.6, 45.2))])),
    (47.1, IMG('physician.jpg', 'A doctor reading, and a Greek inscription · marble tomb, Italy · early 300s', key='physician')),
    (51.4, IMG('aq-theodore.jpg', f'A bishop’s inscription in Latin · {AQ}', key='theodore')),
    (56.9, IMG('page-book.jpg', f'The book on Revelation, its opening · {VPAGE}', key='page-book')),
    (64.4, IMG('inkwell-green.jpg', 'Glazed inkwell · Roman, early 1st century', fit=(1.0, 1.07, 0.5))),
    (68.7, IMG('danube-sun.jpg', 'The sun over the Danube, far downstream in Bulgaria · modern photograph', key='danube-sun')),
    (72.6, IMG('aq-season.jpg', f'One of the seasons · {AQ}', key='season')),
    (76.3, IMG('page-four.jpg', f'“…quattuor euangelia, IIII flumina” · {VPAGE}', key='page-four')),
    (80.9, IMG('silver-gospels.jpg', 'The Gospels in Gothic, a later copy · Italy, early 6th century', key='silver')),
    (84.7, IMG('adam-eve.jpg', 'Adam and Eve · marble Christian tomb · early 300s', key='adam')),
    (88.3, IMG('danube-dawn.jpg', 'Sunrise on the Danube · modern photograph', key='danube-dawn')),
    (92.3, NAME([('Saturday', 0)], sub='the sabbath, the Jewish day of rest')),
    (96.1, CARD('…seem to observe any sabbath with the Jews.', 'Victorinus, on what Christians should not do', width=1100)),
    (101.3, IMG('page-bread.jpg', f'Victorinus’s claim, in his own words · {VPAGE}', key='page-bread-2')),
    (106.0, IMG('aq-floor.jpg', f'Animals and leaves · {AQ}', key='floor')),
    (112.6, IMG('law.jpg', 'Christ among his followers · marble tomb relief · late 300s', key='law')),
    (119.7, IMG('page-reign.jpg', f'On the end of Revelation · {VPAGE}', key='page-reign')),
    (123.5, IMG('sheep-goats.jpg', 'The sheep and the goats are parted · marble tomb lid · about 300, date uncertain', key='sheep')),
    (130.7, IMG('law.jpg', 'Followers beside Christ · marble tomb relief · late 300s', key='law-2')),
    (134.7, IMG('aq-shepherd.jpg', f'The Good Shepherd · {AQ}', key='shepherd')),
    (141.5, NAME([('sacrilegious', 1.6)], sub='what Christians were called: enemies of what is holy')),
    (148.1, CARD('In this kingdom they will be called priests of the Lord, ministers of God…', 'Victorinus')),
    (154.9, CARD('In this kingdom they will drink wine, and be anointed with ointment, and be given over to gladness.', 'Victorinus', width=1250)),
    (162.4, IMG('lamp.jpg', 'Clay lamp · Roman, 5th century', key='lamp')),
    (166.8, IMG('page-jerome.jpg', 'The end of Jerome’s revision, in Latin · printed in 1916', key='page-jerome')),
    (176.0, CARD('…are not to be listened to.', 'Jerome, on those who say that the kingdom will be on earth')),
    (182.4, IMG('page-mercy.jpg', f'“…misericordiam et amorem” · {VPAGE}', key='page-mercy')),
    (186.8, CARD('…study the Scriptures, and labour to know the mysteries of what is preached, and will not do the work of God, that is, mercy and love.',
                 'Victorinus, on certain Christians', width=1300)),
    (197.4, AREA(['Poetovio', 'Cibalae'], ((18.0, 45.7), 9), start=((17.0, 46.0), 11), label_at={'Poetovio': 0, 'Cibalae': 0.8}, notes=[DANUBE, DRAVA])),
    (203.0, IMG('tetrarchs.jpg', 'Four emperors who ruled together · porphyry, about 300 · now in Venice', key='tetrarchs')),
    (207.2, IMG('altars.jpg', 'Altars to the Roman gods · Sirmium', key='altars')),
    (210.3, NAME([('Pollio', 0)], sub='a Christian of Cibalae')),
    (212.9, IMG('inkwell-blue.jpg', 'Glass inkwell · Roman, 1st century', fit=(1.04, 1.1, 0.5))),
    (216.8, IMG('pecs-mausoleum.jpg', 'Marble coffin, 3rd century, in a Christian tomb of the 4th · Sopianae, another town, now Pécs, Hungary', key='mausoleum')),
    (219.5, IMG('pecs-mask.jpg', 'A broken mask on the same coffin', key='mask')),
    (222.7, COURT(NAME([('“What is your office?”', 0), ('“Chief of the lectors.”', 2.4), ('“Which lectors?”', 6.0)], sub='the governor, and Pollio'))),
    (230.2, COURT(CARD('Those who read the divine words to the people.', 'Pollio, as the story tells it', width=1000), 'wall-2')),
    (233.7, IMG('law.jpg', 'Christ giving the law · marble tomb relief · late 300s', key='law-3')),
    (239.8, IMG('goldglass.jpg', 'A mother and child whose names are lost · gold glass, Egypt · early 4th century', fit=(1.0, 1.08, 0.5))),
    (245.9, IMG('bronze-man.jpg', 'A Roman whose name is lost · bronze · 200–250', fit=(1.0, 1.07, 0.5))),
    (251.6, NAME([('the same human condition', 0.2), ('love more than fear', 4.6), ('Of setting slaves free he says nothing', 7.6)], sub='on masters and slaves')),
    (262.8, IMG('aq-shepherd.jpg', f'The Good Shepherd · {AQ}', key='shepherd-2')),
    (268.4, IMG('loaves.jpg', 'Baskets of loaves, and a child · marble Christian tomb · early 300s', key='loaves-child')),
    (274.7, IMG('muses-face.jpg', 'A painted wall · Sirmium · 4th century', key='muses')),
    (280.4, IMG('danube-bend-2.jpg', 'The Danube, in Hungary · modern photograph', key='bend-2')),
    (285.0, IMG('danube-gate.jpg', 'The Danube, farther down, at the Iron Gates · modern photograph', key='gate')),
    (288.9, IMG('pitcher.jpg', 'Glass pitcher · eastern Mediterranean, 300s', fit=(1.0, 1.07, 0.5))),
    (293.0, IMG('pecs-woman.jpg', f'A painted woman, perhaps Mary · tomb at {PECS}', key='woman')),
    (297.2, NAME([('the chains fell', 0.4)], sub='so the story says')),
    (302.2, IMG('bread.jpg', 'Roman loaf, burned black · Herculaneum, Italy · 79', key='bread')),
    (304.7, IMG('danube-bend.jpg', 'The Danube, in Hungary · modern photograph', key='bend')),
    (307.0, IMG('pecs-peter-paul.jpg', f'The sign of Christ, on a tomb wall · {PECS}', key='chirho')),
    (311.1, IMG('constantius.jpg', 'The emperor Constantius · gold coin, 353–361', fit=(1.0, 1.08, 0.5))),
    (318.0, IMG('danube-frozen-2.jpg', 'The Danube in winter, far downstream in Bulgaria · modern photograph', key='frozen')),
    (321.3, AREA(['Sirmium'], ((19.3, 45.1), 6.5), start=((18.8, 45.4), 10), label_at={'Sirmium': 0.2}, notes=[('Danube', (19.7, 45.6)), ('Sava', (18.2, 44.72))])),
    (326.0, IMG('palace-1.jpg', PALACE, key='palace-1')),
    (332.1, NAME([('Heraclian', 0)], sub='a layman · the account comes from his side')),
    (338.6, NAME([('ὁμοούσιος · homoousios', 2.6), ('of one being with the Father', 5.8)], sub='the council of Nicaea, 325')),
    (347.0, IMG('silver-gospels.jpg', 'The Gospels in Gothic, a later copy · Italy, early 6th century', key='silver')),
    (355.3, IMG('palace-7.jpg', PALACE, key='palace-7')),
    (358.7, COURT(CARD('Will no one knock his teeth out?', 'Germinius, the bishop', width=1300))),
    (361.9, IMG('palace-3.jpg', PALACE, key='palace-3')),
    (365.5, COURT(CARD('I baptized you. How did you receive it from me?', 'Germinius', width=1000))),
    (371.7, COURT(CARD('In the name of the Father, and of the Son, and of the Holy Spirit. I did not receive it in a greater God and a lesser God.', 'Heraclian', width=1300), 'wall-2')),
    (381.6, COURT(CARD('You have a good heart… and we have known you from your infancy. Come back to our church.', 'Germinius', width=1200))),
    (390.5, COURT(NAME([('The Father had no beginning', 2.9), ('The Son had his beginning from the Father', 7.9)], sub='what Germinius told the people'))),
    (400.9, COURT(CARD('God from God, light from light.', 'Germinius, on the Son', width=1300))),
    (407.1, COURT(CARD('The Father who sent me is greater than I.', 'Germinius, from the Gospel of John', width=1100))),
    (412.9, COURT(NAME([('Greater only in name', 0)], sub='Heraclian'), 'wall-2')),
    (416.2, COURT(CARD('Then you say that the Son is altogether like the Father?', 'Germinius', width=1100))),
    (422.6, COURT(CARD('Whoever has seen me has seen my Father too.', 'Heraclian, from the same Gospel', width=1100), 'wall-2')),
    (429.0, IMG('danube-sun.jpg', 'The sun over the Danube, far downstream in Bulgaria · modern photograph', key='danube-sun-2')),
    (434.6, IMG('danube-bend-2.jpg', 'Sunlight on the Danube, in Hungary · modern photograph', key='bend-2')),
    (440.4, COURT(NAME([('What has come from God is God', 0.2), ('and the two are one', 3.0)], sub='Heraclian'), 'wall-2')),
    (445.8, IMG('palace-6.jpg', PALACE, key='palace-6')),
    (451.5, IMG('palace-4.jpg', PALACE, key='palace-4')),
    (458.0, IMG('palace-7.jpg', PALACE, key='palace-7')),
    (463.7, COURT(CARD('They have made two peoples out of one!', 'Some on the bishop’s side', width=1300))),
    (467.5, COURT(CARD('Do not, brothers. They do not know what they are saying.', 'Germinius', width=1000))),
    (472.7, IMG('palace-2.jpg', PALACE, key='palace-2')),
    (479.5, IMG('aq-knots.jpg', f'Knots · {AQ}', key='knots')),
    (484.0, AREA(['Aquileia', 'Sirmium'], ((16.6, 45.5), 12), start=((17.0, 45.4), 14), label_at={'Aquileia': 0.8, 'Sirmium': 0}, notes=[('Danube', (19.6, 46.5)), ('Italy', (12.3, 45.0))])),
    (490.3, IMG('aq-inside-2.jpg', 'Aquileia, where the council met in 381 · church floor of the early 4th century', key='inside')),
    (495.4, IMG('aq-octagons.jpg', f'Patterns · {AQ}', key='octagons')),
    (499.7, IMG('pecs-peter-paul.jpg', f'Painted Christian tomb · {PECS}', key='tomb')),
    (504.7, NAME([('Syneros', 0.8)], sub='a martyr of Sirmium')),
    (510.0, IMG('aq-partridge.jpg', f'A bird among leaves · {AQ}', key='partridge')),
    (513.4, IMG('tools-2.jpg', 'Iron tools · Greek or Roman · British Museum, London', key='tools')),
    (516.2, CARD('I was like a stone thrown aside from the building. Now the Lord requires me for his building.', 'Syneros, in his story')),
    (525.1, IMG('pecs-peter-paul.jpg', f'Painted flowers, on a tomb vault · {PECS}', key='flowers')),
    (529.6, NAME([('Petrus', 0), ('Victorinianus', 0.8)])),
    (532.4, CARD('Here rest two innocents…', 'Their gravestone, Sirmium', width=1300)),
    (537.2, NAME([('one year, one month and eight days', 0), ('four years, seven months and fifteen days', 4.0)])),
    (544.9, IMG('aq-stone.jpg', 'Another Latin gravestone, not hers · Aquileia, Italy', key='stone')),
    (549.6, CARD('I, Artemidora, made this tomb for myself while I was alive, beside the lord Syneros: as you go in, on the right, between Fortunatanis and Desiderius.',
                 'Her gravestone, Sirmium', width=1300)),
    (563.4, IMG('sava-2.jpg', 'The Sava, the river of Sirmium · modern photograph', key='sava')),
    (569.2, END),
], DURATION)
