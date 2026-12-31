from briefvideo import *

SERIES = 'What Life Do You Lead?'
AUDIO = 'Sandbox/Brief-Videos/episodes/what-life-do-you-lead/audio/what-life-do-you-lead.mp3'
DURATION = 359.5
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(4, 50, 27, 48, 12600)
CITY.update({
    'Rome': (12.5, 41.9), 'Flavia Neapolis': (35.26, 32.22), 'Cappadocia': (34.8, 38.7), 'Phrygia': (30.2, 38.75),
})
NOW = {'Rome': 'Italy', 'Flavia Neapolis': 'now Nablus', 'Cappadocia': 'region, Turkey', 'Phrygia': 'region, Turkey'}
MIDDLE = ('Mediterranean Sea', (19.5, 34.6))
WIDE = ((25.8, 37.0), 35)
DARK = (26, 24, 22)


def AREA(names, end, start=WIDE, **more):
    return PLACES(names, (start, end), now=NOW, **more)


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


def COURT(card, wall='hadrian-temple-2.jpg', key='wall'):
    """Words of the trial over darkened columns; the wall drifts with the film's own clock."""
    def fn(tl, dur):
        fr = card(tl, dur)
        back = frames_kb(img(wall), KEYS[key], min(max(tl, 0) / max(dur, 8), 1))
        back = Image.blend(back, Image.new('RGB', (W, H), (12, 11, 10)), 0.74)
        ink = fr.convert('L').point(lambda v: max(0, min(255, int((v - 34) * 1.35))))
        return Image.composite(fr, back, ink)
    return fn


def ASK(text, who='Rusticus', at=0):
    return NAME([('“' + text + '”', at)], sub=who)


HADRIAN = 'A temple of Justin’s time · to the emperor Hadrian, made a god · Rome, 145'

timeline([
    (0.0, OPENING(IMG('hadrian-temple.jpg', '', key='temple'), 'What Life Do You Lead?', 'The trial of Justin and six others in Rome, about 165')),
    (4.8, NAME([('Ptolemaeus', 0)], sub='a Christian teacher in Rome')),
    (8.92, IMG('rome-woman.jpg', 'A Roman woman whose name is lost · marble · 150–175', fit=(1.0, 1.07, 0.5))),
    (17.4, IMG('market.jpg', 'Rome · Trajan’s Market, about 110, with later building above · modern photograph', key='market')),
    (23.6, NAME([('Was he a Christian?', 0.2), ('He said that he was.', 1.6)])),
    (29.62, NAME([('Lucius', 0.6)])),
    (32.38, CARD('Why have you punished this man? He is not a murderer or a thief. He has only confessed to the name of Christian.', 'Lucius, as Justin reports him', width=1300)),
    (40.58, NAME([('“I think that you are one of them too.”', 0), ('“Certainly I am.”', 4.1)])),
    (49.48, IMG('justin.jpg', 'Later imagining · Justin · wall painting by Theophanes the Cretan, Mount Athos · 1546', fit=(1.0, 1.06, 0.4))),
    (55.32, CARD('I too expect to be plotted against.', 'Justin')),
    (59.36, IMG('nablus.jpg', 'Nablus, the later town on the site of Justin’s birthplace · about 1890–1900', key='nablus')),
    (65.66, IMG('plato.jpg', 'Plato · marble, Roman copy', fit=(1.0, 1.07, 0.5))),
    (71.86, IMG('street.jpg', 'A Roman street of shops and upper rooms · Trajan’s Market, Rome · about 110', key='street')),
    (77.58, IMG('sea.jpg', 'The Mediterranean, at Cyprus · modern photograph · Justin does not say which sea', key='sea')),
    (84.4, IMG('prophets.jpg', 'The prophet Zechariah, in Greek · scroll from Nahal Hever, Judaea · about 50 BC–AD 50', key='prophets')),
    (89.96, CARD('At once a fire was lit in my soul, and a love took hold of me, for the prophets, and for those who are friends of Christ.', 'Justin')),
    (99.92, IMG('statuette.jpg', 'A philosopher in his cloak · bronze, Roman · 1st century BC', fit=(1.0, 1.07, 0.5))),
    (106.88, IMG('lararium.jpg', 'Household gods at an altar · wall painting, Terzigno, Italy · 1st century BC', key='lararium')),
    (112.18, CARD('You can kill us, but you cannot harm us.', 'Justin, to the emperor')),
    (117.4, IMG('forum-dawn.jpg', 'The Roman Forum and the Palatine Hill, Rome · modern photograph', key='forum')),
    (122.66, IMG('gilt-head.jpg', 'Marcus Aurelius · gilded bronze, from his statue on horseback, Rome · about 175', fit=(1.0, 1.07, 0.5))),
    (127.0, IMG('meditations.jpg', 'Marcus Aurelius, on what he learned from Rusticus · his Meditations, Greek and Latin · printed 1704', key='meditations')),
    (131.0, IMG('hadrian-temple-2.jpg', 'A temple of Justin’s time, Rome · we do not know where the court sat', key='temple-2')),
    (134.4, IMG('stylus.jpg', 'Bronze pen, for writing on wax · Roman · 1st–2nd century', key='stylus')),
    (137.44, COURT(ASK('What life do you lead?'))),
    (141.3, COURT(CARD('One without blame, and no one can condemn it.', 'Justin', width=900), 'hadrian-temple.jpg', 'wall-2')),
    (146.2, COURT(ASK('What teachings do you follow?'))),
    (148.5, COURT(CARD('I have tried to learn them all. But I have given myself to the true teachings, those of the Christians, even if they do not please those whose beliefs are false.', 'Justin', width=1300), 'hadrian-temple.jpg', 'wall-2')),
    (161.9, COURT(NAME([('“And those are the teachings that please you?”', 0), ('“Yes.”', 3.0)]))),
    (167.22, IMG('sea-sun.jpg', 'The sun on the Mediterranean, at Cyprus · modern photograph', key='sun')),
    (173.0, IMG('shepherd.jpg', 'Christ as the Good Shepherd · marble, Asia Minor · about 280–290', fit=(1.0, 1.06, 0.4))),
    (177.4, IMG('isaiah.jpg', 'The prophet Isaiah, in Hebrew · scroll from Qumran, Judaea · about 125 BC', key='isaiah')),
    (180.9, COURT(ASK('Where do you meet?'))),
    (183.4, COURT(CARD('Wherever each of us chooses, and is able. Do you suppose that we could all meet in one place?', 'Justin'), 'hadrian-temple.jpg', 'wall-2')),
    (191.66, IMG('baths.jpg', 'A bathhouse of Justin’s time · Baths of Neptune, Ostia, the port of Rome · finished in 139', key='baths')),
    (200.2, IMG('baths-wide.jpg', 'A bathhouse of Justin’s time · Baths of Neptune, Ostia, the port of Rome · finished in 139', key='baths-wide-2')),
    (205.4, COURT(NAME([('“So you are a Christian?”', 0), ('“Yes. I am a Christian.”', 2.4)]))),
    (214.5, COURT(NAME([('Chariton', 0.5)], sub='a Christian “by the command of God”'))),
    (220.06, COURT(CARD('I am a Christian, by the gift of God.', 'Charito'), 'hadrian-temple.jpg', 'wall-2')),
    (227.6, COURT(CARD('I too am a Christian, and I share the same hope.', 'Euelpistus', width=900), 'hadrian-temple.jpg', 'wall-2')),
    (233.7, COURT(ASK('Did Justin make you Christians?'))),
    (237.6, COURT(CARD('I have been a Christian for a long time.', 'Hierax'), 'hadrian-temple.jpg', 'wall-2')),
    (242.2, COURT(NAME([('“I am a Christian too.”', 0), ('“We received it from our parents.”', 4.6)], sub='Paeon'))),
    (249.72, IMG('family.jpg', 'A family whose names are lost · marble tomb relief, Roman · 2nd–3rd century', key='family')),
    (258.1, COURT(ASK('Where are your parents?'))),
    (261.4, IMG('erciyes.jpg', 'Cappadocia, now in Turkey · Mount Erciyes · modern photograph', key='erciyes')),
    (266.24, AREA(['Rome', 'Cappadocia', 'Phrygia'], ((25.5, 38.9), 33), start=((25.5, 38.8), 36), label_at={'Rome': 0, 'Cappadocia': 0, 'Phrygia': 5.4}, below=('Cappadocia',), notes=[MIDDLE])),
    (272.7, IMG('phrygia-hills.jpg', 'Phrygia, now in Turkey · modern photograph', key='phrygia')),
    (276.6, COURT(NAME([('“Surely you are not a Christian too?”', 0.4), ('“I am.”', 4.2)], sub='Rusticus, and Liberianus'))),
    (283.9, IMG('hadrian-temple.jpg', HADRIAN, key='temple-3')),
    (287.6, COURT(CARD('…are you convinced that you will go up to heaven?', 'Rusticus', width=1000), 'hadrian-temple.jpg', 'wall-2')),
    (296.92, COURT(ASK('So you suppose that you will go up?'))),
    (299.4, COURT(CARD('I do not suppose it. I am certain of it.', 'Justin'), 'hadrian-temple.jpg', 'wall-2')),
    (304.2, COURT(ASK('If you do not obey, you will be punished.'))),
    (308.6, COURT(CARD('It is our prayer that by being punished we may be saved.', 'Justin', width=1000), 'hadrian-temple.jpg', 'wall-2')),
    (314.12, COURT(NAME([('Euelpistus, a slave of the emperor', 3.0), ('Christ had set him free', 8.4)], sub='from a fuller account of the trial'), 'hadrian-temple.jpg', 'wall-2')),
    (325.16, IMG('sacrifice.jpg', 'Marcus Aurelius making a sacrifice to the gods · marble relief, Rome · 176–180', fit=(1.0, 1.07, 0.5))),
    (334.5, COURT(CARD('Those who have refused to sacrifice are to be scourged and led away, as the laws require.', 'Rusticus'), 'hadrian-temple.jpg', 'wall-2')),
    (342.6, NAME([('Justin', 0), ('Chariton', 0.4), ('Charito', 0.8), ('Euelpistus', 1.2), ('Hierax', 1.6), ('Paeon', 2.0), ('Liberianus', 2.4)])),
    (349.2, IMG('forum-dawn.jpg', 'The Roman Forum and the Palatine Hill, Rome · modern photograph', key='forum-2')),
    (353.4, END),
], DURATION)
