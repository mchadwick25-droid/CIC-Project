from briefvideo import *

SERIES = 'What Life Do You Lead?'
AUDIO = 'Sandbox/Brief-Videos/episodes/what-life-do-you-lead/audio/what-life-do-you-lead.mp3'
DURATION = 399.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(4, 50, 27, 48, 12600)
CITY.update({
    'Rome': (12.5, 41.9), 'Flavia Neapolis': (35.26, 32.22), 'Cappadocia': (34.8, 38.7),
})
NOW = {'Rome': 'Italy', 'Flavia Neapolis': 'now Nablus', 'Cappadocia': 'region, Turkey'}
MIDDLE = ('Mediterranean Sea', (19.5, 34.6))
WIDE = ((25.8, 37.0), 35)
DARK = (26, 24, 22)


def AREA(names, end, start=WIDE, **more):
    return PLACES(names, (start, end), now=NOW, **more)


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


TRIAL = 'The trial record'

timeline([
    (0.0, OPENING(IMG('baths-wide.jpg', '', key='baths-wide'), 'What Life Do You Lead?', 'A story from Scattered Households · Rome, 2nd century')),
    (4.7, IMG('baths.jpg', 'A bathhouse of Justin’s time · Baths of Neptune, Ostia, the port of Rome · finished in 139', key='baths')),
    (7.3, IMG('cloak.jpg', 'A philosopher in his cloak · marble statuette · Roman, 1st–2nd century', fit=(1.0, 1.07, 0.5))),
    (15.26, AREA(['Rome', 'Flavia Neapolis'], WIDE, label_at={'Flavia Neapolis': 0.3, 'Rome': 0.0}, notes=[MIDDLE])),
    (18.4, IMG('nablus.jpg', 'Nablus, the later town on the site of Justin’s birthplace · about 1890–1900', key='nablus')),
    (21.82, IMG('chrysippus.jpg', 'Chrysippus, a founder of Stoic teaching · marble, Roman copy · 1st century', fit=(1.0, 1.07, 0.5))),
    (27.66, IMG('antoninus-coin.jpg', 'Bronze coin of the emperor Antoninus Pius · 143–144', fit=(1.0, 1.07, 0.5))),
    (30.84, IMG('globe.jpg', 'A globe · wall painting, Boscoreale, Italy · about 50–40 BC', fit=(1.0, 1.07, 0.5))),
    (36.4, IMG('plato.jpg', 'Plato · marble, Roman copy', fit=(1.0, 1.07, 0.5))),
    (40.0, IMG('academy.jpg', 'Philosophers, often called Plato’s Academy · mosaic, Pompeii, Italy · 1st century BC', key='academy')),
    (43.92, IMG('sea.jpg', 'The Mediterranean, at Cyprus · modern photograph · Justin does not say which sea', key='sea')),
    (60.22, IMG('prophets.jpg', 'The prophet Zechariah, in Greek · scroll from Nahal Hever, Judaea · about 50 BC–AD 50', key='prophets')),
    (71.4, CARD('At once a fire was lit in my soul, and a love took hold of me, for the prophets, and for those who are friends of Christ.', 'Justin')),
    (80.8, IMG('cloak.jpg', 'A philosopher in his cloak · marble statuette · Roman, 1st–2nd century', fit=(1.07, 1.0, 0.5))),
    (88.26, IMG('lamp-2.jpg', 'Clay oil lamp · Roman · about 100', key='lamp')),
    (97.66, IMG('lararium.jpg', 'Household gods at an altar · wall painting, Terzigno, Italy · 1st century BC', key='lararium')),
    (101.5, IMG('justin.jpg', 'Later imagining · Justin · wall painting by Theophanes the Cretan, Mount Athos · 1546', fit=(1.0, 1.06, 0.4))),
    (112.72, IMG('antoninus.jpg', 'The emperor Antoninus Pius · marble · 138–161', fit=(1.0, 1.07, 0.5))),
    (117.8, IMG('marcus.jpg', 'Marcus Aurelius · marble · 2nd century', fit=(1.0, 1.07, 0.5))),
    (123.74, IMG('man-2.jpg', 'A man whose name is lost · painted portrait, Egypt · 140–170', fit=(1.0, 1.07, 0.5))),
    (128.9, CARD('…and I am one of them.', 'Justin, to the emperor')),
    (131.64, IMG('justin-ms.jpg', 'The first page of the chief manuscript of Justin’s writings · copied in the 1360s', key='ms')),
    (141.42, NAME([('christianos', 1.0), ('chrestos', 2.6)], sub='“Christian”, and “a good or kindly person”')),
    (149.3, IMG('young-woman.jpg', 'A young woman whose name is lost · painted portrait, Egypt · 90–120', fit=(1.0, 1.07, 0.5))),
    (157.1, CARD('You can kill us, but you cannot harm us.', 'Justin, to the emperor')),
    (161.24, IMG('forum-dawn.jpg', 'The Roman Forum and the Palatine Hill, Rome · modern photograph', key='forum')),
    (172.46, IMG('rome-woman.jpg', 'A young woman whose name is lost · marble, Roman · 150–175', fit=(1.0, 1.07, 0.5))),
    (181.1, IMG('baths-mosaic.jpg', 'Floor of the Baths of Neptune, Ostia, the port of Rome · about 139', key='baths-mosaic')),
    (188.08, IMG('market.jpg', 'Rome · Trajan’s Market, about 110, with later building above · modern photograph', key='market-2')),
    (197.5, NAME([('Ptolemaeus', 0)], sub='the man who had taught her')),
    (202.22, NAME([('Lucius', 0.6)])),
    (205.26, CARD('Why have you punished this man? He is not a murderer or a thief. He has not been convicted of any crime. He has only confessed to the name of Christian.', 'Lucius, as Justin reports him', width=1400)),
    (216.4, NAME([('“I think that you are one of them too.”', 1.2), ('“Certainly I am.”', 4.4)])),
    (226.24, IMG('justin-ms.jpg', 'The first page of the chief manuscript of Justin’s writings · copied in the 1360s', key='ms-3')),
    (229.04, CARD('I too expect to be plotted against.', 'Justin')),
    (233.58, IMG('marcus-coin.jpg', 'The emperor Marcus Aurelius · silver coin · 176–177', fit=(1.0, 1.07, 0.5))),
    (238.4, NAME([('Junius Rusticus', 0.6)], sub='prefect of Rome')),
    (243.94, IMG('trial-90v.jpg', TRIAL + ' · in Greek, copied in 890 · Bibliothèque nationale de France, Paris', key='trial')),
    (248.66, NAME([('“What life do you lead?”', 0)], sub='Rusticus')),
    (252.1, CARD('One without blame, and no one can condemn it.', 'Justin')),
    (257.1, NAME([('“What teachings do you follow?”', 0)], sub='Rusticus')),
    (259.4, CARD('I have tried to learn them all. But I have given myself to the true teachings, those of the Christians.', 'Justin')),
    (267.98, IMG('trial-90v.jpg', TRIAL + ' · in Greek, copied in 890 · Bibliothèque nationale de France, Paris', key='trial-2')),
    (278.52, IMG('baths.jpg', 'A bathhouse of Justin’s time · Baths of Neptune, Ostia, the port of Rome · finished in 139', key='baths-2')),
    (290.48, CARD('I am a Christian, by the gift of God.', 'Charito')),
    (299.0, NAME([('“Did Justin make you Christians?”', 0)], sub='Rusticus')),
    (302.4, CARD('I have been a Christian for a long time.', 'Hierax')),
    (307.2, NAME([('“I am a Christian too.”', 0), ('“We received it from our parents.”', 6.1)], sub='Paeon')),
    (315.48, IMG('trial-90v.jpg', TRIAL + ' · in Greek, copied in 890 · Bibliothèque nationale de France, Paris', key='trial-3')),
    (326.96, AREA(['Rome', 'Cappadocia'], ((25.5, 38.8), 33), start=((25.5, 38.8), 34), label_at={'Cappadocia': 4.6}, below=('Cappadocia',), notes=[MIDDLE])),
    (334.5, IMG('cappadocia.jpg', 'Cappadocia, now in Turkey · modern photograph', key='cappadocia')),
    (339.0, IMG('phrygia-hills.jpg', 'Phrygia, now in Turkey · modern photograph', key='phrygia')),
    (342.5, IMG('trial-90v.jpg', TRIAL + ' · in Greek, copied in 890 · Bibliothèque nationale de France, Paris', key='trial-4')),
    (347.6, CARD('…are you convinced that you will go up to heaven?', 'Rusticus')),
    (357.02, NAME([('“So you suppose that you will go up?”', 0)], sub='Rusticus')),
    (360.1, CARD('I do not suppose it. I am certain of it.', 'Justin')),
    (365.04, NAME([('“If you do not obey, you will be punished.”', 0)], sub='Rusticus')),
    (369.4, CARD('It is our prayer that by being punished we may be saved.', 'Justin')),
    (375.12, IMG('sacrifice.jpg', 'Marcus Aurelius making a sacrifice to the gods · marble relief, Rome · 176–180', fit=(1.0, 1.07, 0.5))),
    (385.92, IMG('orant.jpg', 'A woman praying · Catacomb of Domitilla, Rome · late 3rd century · colour copy, 1903', key='orant')),
    (393.2, END),
], DURATION)
