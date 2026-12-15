from briefvideo import *

SERIES = 'Scattered Households'
AUDIO = 'cft-website/audio/tree/post-apostolic-house-church.mp3'
AUDIO_PATCHES = [('opening-sentence.mp3', 0.0, 7.95, 8.29)]
DURATION = 790.0

CITY.update({
    'Rome': (12.5, 41.9), 'Corinth': (22.93, 37.94), 'Smyrna': (27.14, 38.42), 'Bithynia': (29.92, 40.77),
    'Lyon and Vienne': (4.85, 45.65), 'Philippi': (24.29, 41.01), 'Antioch': (36.16, 36.2),
    'Lyon': (4.83, 45.76), 'Vienne': (4.87, 45.52), 'Philomelium': (31.42, 38.36), 'Asia': (29.2, 39.8),
})

CLEMENT = 'first-clement.jpg'
HERMAS = 'hermas-sinaiticus.jpg'
POLYCARP = 'Later imagining · Polycarp · mosaic, Ravenna, 6th century'
DIDACHE = NAME([('The Teaching of the Twelve Apostles', 0)], sub='also called the Didache')
ANTIQUE = (26, 24, 22)

timeline([
    # Part 1
    (0.0, TITLE(IMG('marcus-aurelius.jpg', 'Marcus Aurelius, emperor at the time · marble head, 2nd century · Heraklion',
                    fit=(1.0, 1.08, 0.45)), 'Above the bath of Timotheus', 1)),
    (4.78, IMG('justin.jpg', 'Later imagining · Justin · Theophanes the Cretan, 1546', fit=(1.0, 1.10, 0.4))),
    (9.1, PIN('Rome', (((12.5, 41.9), 9), ((12.5, 41.9), 6)))),
    (16.8, IMG('ostia.jpg', 'Later imagining · Roman apartment house, Ostia · drawn by Italo Gismondi, 1923',
               fit=(1.02, 1.12, 0.5))),
    (25.72, SCATTER(['Rome', 'Corinth', 'Smyrna', 'Bithynia', 'Philippi', 'Antioch', 'Lyon and Vienne'],
                    (((12.5, 41.9), 6), ((20.5, 41.5), 46)))),
    (33.12, IMG(CLEMENT, 'First Clement, a second-century church letter · copy in the Codex Alexandrinus, 5th century',
                key='clement-open')),
    (39.68, IMG('fractio-panis.jpg', 'A meal scene, often called “Breaking the bread” · Catacomb of Priscilla, Rome · 2nd–4th century',
                key='fractio')),
    (50.32, LETTERS([('Rome', 'Corinth'), ('Smyrna', 'Philippi'), ('Smyrna', 'Philomelium'), ('Lyon', 'Asia')],
                    (((20.5, 41.5), 40), ((18.5, 41.8), 40)))),
    (57.96, QUOTECARD('They live in their own homelands, but as resident foreigners.', 'Letter to Diognetus 5',
                      greek='πατρίδας οἰκοῦσιν ἰδίας, ἀλλ’ ὡς πάροικοι', width=1000)),
    (67.62, IMG('slaves-relief.jpg', 'Slaves in chains · relief from Smyrna · about 200', key='slaves')),
    (79.08, ARC('Rome', 'Corinth', (((20.5, 41.5), 30), ((17.8, 40.2), 20)))),
    (88.4, IMG(CLEMENT, 'First Clement · Codex Alexandrinus, 5th century · photographed 1856', key='clement')),
    (119.1, IMG('trajan.jpg', 'The emperor Trajan, who reigned 98–117 · marble bust · Venice', fit=(1.0, 1.08, 0.5))),
    (124.6, PLACES([], (((26, 40), 22), ((29.5, 40.6), 12)), region=('Bithynia', (30.6, 40.55), 170))),
    (135.3, IMG('pliny-letters.jpg', 'Pliny’s letters, book 1 · a 15th-century copy', key='pliny')),
    (143.4, NAME([('Justin’s companions at his trial', 0), ('Euelpistus', 15.6), ('Charito', 22.1)])),
    (170.4, IMG('justin.jpg', 'Later imagining · Justin · Theophanes the Cretan, 1546', fit=(1.06, 1.0, 0.4))),
    (182.0, IMG('polycarp-ravenna.jpg', POLYCARP, fit=(1.0, 1.08, 0.4))),
    (190.8, IMG(HERMAS, 'The Shepherd of Hermas · Codex Sinaiticus, 4th century', fit=(1.0, 1.06, 0.5))),
    # Part 2
    (197.4, TITLE(IMG('dura-baptistery.jpg', 'The baptistery, Dura-Europos church, Syria · about 232, some 80 years after Justin',
                      fit=(1.0, 1.08, 0.5)), 'The newly washed', 2)),
    (211.6, NAME([('Justin’s First Apology', 0)], sub='a defense of the Christians, written about 150')),
    (223.0, IMG('dura-paralytic.jpg', 'Christ heals the paralyzed man · Dura-Europos · about 232', fit=(1.0, 1.08, 0.45))),
    (233.8, IMG('glass-cup.jpg', 'Roman glass cup · 1st–2nd century', key='cup')),
    (239.5, IMG('fractio-panis.jpg', 'A meal scene, often called “Breaking the bread” · Catacomb of Priscilla · 2nd–4th century',
                key='fractio-2')),
    (255.1, IMG('bread-and-fish.jpg', 'Bread and fish · Catacomb of Callixtus, early 3rd century · copy, 1903',
                fit=(1.0, 1.08, 0.5))),
    (263.1, DIDACHE),
    (272.3, QUOTECARD('As this broken bread was scattered over the hills, and was gathered together and became one, '
                      'so let your church be gathered from the ends of the earth into your kingdom.',
                      'The Didache 9.4', bg=ANTIQUE, width=1300)),
    (284.9, NAME([('Fast on Wednesdays and Fridays', 0), ('Pray the Lord’s Prayer three times a day', 7.3)], sub='The Didache 8')),
    (295.3, NAME([('The first day', 0)], sub='the day God made the world, and the day Jesus Christ rose')),
    (311.4, NAME([('The memoirs of the apostles', 0)], sub='which they called Gospels')),
    (318.8, IMG('good-shepherd-lucina.jpg', 'The Good Shepherd · Crypt of Lucina, Rome, early 3rd century · copy, 1903',
                fit=(1.0, 1.06, 0.5))),
    (341.5, NAME([('Aristides of Athens', 0)], sub='writing to an emperor')),
    (350.3, ROUTE(['Smyrna', 'Philippi'], (((26, 39.5), 14), ((25.6, 39.6), 10)), start=4.0, leg=2.5)),
    (372.2, NAME([('Ignatius greets them by name', 0), ('the house of Tavias', 8.1), ('the wife of Epitropus', 9.3)],
                 sub='in his letters to Smyrna and to its bishop, Polycarp')),
    (386.5, NAME([('Brothers, without distinction', 0)], sub='Aristides, on masters and their believing slaves')),
    # Part 3
    (395.9, TITLE(PLACES(['Lyon', 'Vienne'], (((8, 44), 24), ((5.6, 45.0), 13)), label_at={'Lyon': 1.4, 'Vienne': 0.6},
                         below=('Vienne',)), 'Shut out at Lyon', 3)),
    (407.6, IMG('lyon-fourviere.jpg', 'Roman Lyon · as it is today', key='lyon')),
    (425.4, NAME([('Accused by their own slaves', 0)], sub='frightened, and urged on by soldiers')),
    (434.4, NAME([('Celsus', 0)], sub='a pagan philosopher')),
    (443.8, IMG('alexamenos.jpg', 'A graffito mocking a Christian: “Alexamenos worships his god” · Rome · usually dated about 200',
                fit=(1.0, 1.12, 0.35))),
    (456.7, PLACES(['Rome'], (((12.5, 41.9), 14), ((12.5, 41.9), 9)))),
    (471.7, IMG('pothinus.jpg', 'Later imagining · Pothinus · after J.-B. Frénet, 1854', fit=(1.0, 1.08, 0.5))),
    (489.3, IMG('blandina.jpg', 'Later imagining · Blandina · Jan Luyken, 1685', key='blandina')),
    (498.8, IMG('lyon-amphitheater.jpg', 'Amphitheater, Lyon · as it is today', key='amphitheater')),
    (512.7, NAME([('Biblias', 2.3)])),
    (521.5, IMG('lyon-amphitheater-night.jpg', 'Amphitheater, Lyon · as it is today', key='amphitheater-night')),
    (537.0, NAME([('Alcibiades', 0), ('Attalus', 8.3)], sub='prisoners at Lyon')),
    (560.7, IMG('good-shepherd-callixtus.jpg', 'The Good Shepherd · Catacomb of Callixtus · 250–300', fit=(1.0, 1.1, 0.4))),
    # Part 4
    (587.1, TITLE(ROUTE(['Antioch', 'Smyrna', 'Rome'], (((25, 39), 32), ((24.5, 39.5), 32)), start=2.2, leg=3.0),
                  'Sent on from Smyrna', 4)),
    (597.3, NAME([('Do nothing in the church without the overseer', 0)], sub='Ignatius, to Smyrna')),
    (614.1, IMG('polycarp-ravenna.jpg', POLYCARP, fit=(1.1, 1.0, 0.3))),
    (628.7, IMG('polycarp-stake.jpg', 'Later imagining · Polycarp at the stake · fresco, Dionysiou monastery, Mount Athos · '
                '16th century or later', key='stake')),
    (639.8, STRANDS(('The letter, sent on', [('Smyrna', 'the church writes', 0.3), ('Philomelium', 'receives it', 0.9),
                                             ('farther away', 'sent on', 1.5)]),
                    ('What the note at its end says', [('Irenaeus', 'Polycarp’s disciple', 4.1), ('Caius', 'copies his copy', 4.6),
                                                       ('Socrates', 'a copyist, at Corinth', 7.1),
                                                       ('Pionius', 'writes it out again', 11.3)]))),
    (654.9, IMG('smyrna-agora.jpg', 'Agora of Smyrna · as it is today', key='agora')),
    (672.9, DIDACHE),
    (681.3, NAME([('Break bread and give thanks', 0), ('after confessing your wrongs', 4.5)], sub='The Didache 14')),
    (700.6, NAME([('Share everything with a brother in need', 0), ('and call nothing your own', 0.8)], sub='The Didache 4')),
    (713.5, IMG(HERMAS, 'The Shepherd of Hermas · Codex Sinaiticus, 4th century', fit=(1.0, 1.1, 0.5))),
    (736.4, QUOTECARD('Instead of fields, then, buy souls in trouble, each as you are able.',
                      'Hermas, The Shepherd, Similitude 1.8', bg=ANTIQUE)),
    (752.6, IMG('muratorian.jpg', 'The Muratorian list · an 8th-century copy', key='muratorian')),
    (783.4, END),
], DURATION)
