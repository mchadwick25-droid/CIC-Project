from briefvideo import *

SERIES = 'Like a Lyre'
AUDIO = 'Sandbox/Brief-Videos/episodes/like-a-lyre/audio/like-a-lyre.mp3'
DURATION = 618.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(4, 38, 30, 46, 12600)
CITY.update({
    'Pepouza': (29.46, 38.41), 'Tymion': (29.43, 38.49), 'Hierapolis': (29.13, 37.93), 'Laodicea': (29.11, 37.84),
    'Aizanoi': (29.61, 39.20), 'Ephesus': (27.34, 37.94), 'Smyrna': (27.14, 38.42), 'Philadelphia': (28.52, 38.35),
    'Constantinople': (28.97, 41.01), 'Rome': (12.5, 41.9), 'Carthage': (10.33, 36.85),
})
NOW = {'Pepouza': 'near Karayakuplu, Turkey', 'Tymion': 'likely site, Turkey', 'Carthage': 'by Tunis, Tunisia',
       'Ephesus': 'near Selçuk, Turkey', 'Smyrna': 'now İzmir, Turkey', 'Constantinople': 'now Istanbul',
       'Philadelphia': 'now Alaşehir, Turkey', 'Hierapolis': 'at Pamukkale, Turkey', 'Rome': 'Italy'}
AEGEAN, MIDDLE = ('Aegean Sea', (25.3, 38.6)), ('Mediterranean Sea', (18.6, 35.2))
PHRYGIA = ('Phrygia', (30.2, 38.75))
WEST = ((28.3, 38.6), 13)
SPAN = ((21.6, 38.0), 28)
DARK = (26, 24, 22)


def AREA(names, start, end, **more):
    return PLACES(names, (start, end), now=NOW, **more)


timeline([
    (0.0, OPENING(IMG('phrygia-hills.jpg', '', key='hills'), 'Like a Lyre', 'The Christians of the New Prophecy, 2nd–6th century')),
    (4.5, AREA([], SPAN, WEST, region=(*PHRYGIA, 230), notes=[AEGEAN])),
    (10.48, IMG('orpheus.jpg', 'Orpheus with his lyre · floor mosaic, Miletus, western Turkey · about 200', key='orpheus')),
    (22.26, QUOTECARD('Look, it is the Lord who takes people’s hearts out of themselves, and gives them hearts.', 'Montanus', bg=DARK, width=1200)),
    (29.94, NAME([('Priscilla', 2.1), ('Maximilla', 3.0)])),
    (34.84, QUOTECARD('Do not listen to me. Listen to Christ.', 'Maximilla', bg=DARK)),
    (39.78, IMG('nlr.jpg', 'Eusebius, who quotes their opponents · copied in Syriac, 462', key='nlr')),
    (46.77, NAME([('The New Prophecy', 1.6), ('Montanists', 5.0)], sub='the first name was their own')),
    (52.58, IMG('john-met.jpg', 'The Gospel of John, in Greek · Egypt, 4th century', key='john')),
    (60.42, QUOTECARD('We must receive the charismata.', 'Their words, as an opponent gives them', bg=DARK)),
    (68.64, IMG('p66.jpg', 'The Gospel of John · Papyrus 66, Egypt · about 200', key='p66')),
    (80.18, NAME([('Paraclete', 2.0), ('the Advocate', 3.3)], sub='John 14:16')),
    (87.22, IMG('phrygia-field.jpg', 'Phrygia · modern photograph', key='field')),
    (94.92, IMG('philip-tomb.jpg', 'Shown as the tomb of Philip · Hierapolis, Phrygia', key='tomb')),
    (100.1, IMG('philip-church.jpg', 'Church of St Philip, Hierapolis, Phrygia · 5th century', key='church')),
    (107.4, IMG('nlr.jpg', 'Eusebius, who quotes this opponent · copied in Syriac, 462', key='nlr-2')),
    (116.94, IMG('hierapolis-street.jpg', 'A main street of Hierapolis, Phrygia', key='street')),
    (124.98, QUOTECARD('The righteous will shine a hundred times brighter than the sun, and the little ones among you who are saved a hundred times brighter than the moon.',
                       'Montanus', bg=DARK, width=1400)),
    (136.84, QUOTECARD('After me there will be no prophet any more, but the end.', 'Maximilla', bg=DARK)),
    (143.0, NAME([('synteleia', 1.2), ('the end of the age', 4.6)], sub='Matthew 24:3')),
    (148.94, AREA(['Hierapolis', 'Pepouza', 'Tymion'], WEST, ((29.4, 38.35), 3.2), label_at={'Hierapolis': 0.6, 'Pepouza': 4.6, 'Tymion': 5.8}, below=('Pepouza',), notes=[('Phrygia', (30.3, 38.75))])),
    (157.84, IMG('canyon.jpg', 'Ulubey Canyon, in the country around Pepouza · modern photograph', key='canyon')),
    (163.6, IMG('laodicea-street.jpg', 'A main street of Laodicea, Phrygia', key='laodicea')),
    (173.88, IMG('p75.jpg', 'The Gospel of Luke · Papyrus 75, Egypt · 3rd century', key='p75')),
    (183.56, IMG('jonah-praying.jpg', 'The prophet Jonah · marble, Asia Minor · about 280–290', key='jonah')),
    (188.0, NAME([('ecstasy', 2.5), ('“outside himself”', 4.2)], sub='Greek ekstasis')),
    (194.48, AREA(['Carthage', 'Pepouza'], SPAN, SPAN, label_at={'Pepouza': 3.0}, notes=[MIDDLE])),
    (201.62, IMG('carthage-baths.jpg', 'Carthage, North Africa · baths of the 2nd century', key='baths')),
    (206.26, QUOTECARD('I am the Lord God Almighty, dwelling in a human being.', 'Montanus, as Epiphanius reports him', bg=DARK)),
    (213.44, NAME([('Epiphanius', 1.2)], sub='a bishop in Cyprus, writing about 375')),
    (218.26, IMG('orpheus.jpg', 'Orpheus with his lyre · floor mosaic, Miletus, western Turkey · about 200', key='orpheus-2')),
    (227.56, IMG('phrygia-rock.jpg', 'Rock of Phrygia · modern photograph', key='rock')),
    (232.42, IMG('hierapolis-tombs.jpg', 'Road through the cemetery, Hierapolis, Phrygia', key='tombs')),
    (239.28, AREA(['Ephesus', 'Smyrna', 'Philadelphia', 'Hierapolis'], WEST, ((28.4, 38.3), 7),
                  label_at={'Ephesus': 0.8, 'Smyrna': 1.2, 'Philadelphia': 1.6, 'Hierapolis': 2.0},
                  notes=[('Roman province of Asia', (28.6, 39.1))], below=('Ephesus', 'Hierapolis'))),
    (245.72, IMG('shepherd.jpg', 'A shepherd and his sheep · marble, Asia Minor · about 280–290', key='shepherd')),
    (250.88, QUOTECARD('I am driven from the sheep like a wolf. I am not a wolf. I am word, and spirit, and power.', 'The spirit, through Maximilla', bg=DARK, width=1200)),
    (262.72, IMG('marcus-coin.jpg', 'Marcus Aurelius, emperor 161–180 · silver coin', fit=(1.0, 1.06, 0.4))),
    (268.6, IMG('aizanoi-temple.jpg', 'Temple of Zeus, Aizanoi, Phrygia · begun about 92', key='temple')),
    (274.94, IMG('severus-gold.jpg', 'Gold coin of Septimius Severus · 194–195', fit=(0.95, 1.02, 0.4))),
    (281.3, IMG('severus-coin.jpg', 'Silver coin of Septimius Severus · 202–210', key='silver')),
    (286.62, AREA(['Pepouza', 'Carthage'], WEST, SPAN, label_at={'Carthage': 4.3}, notes=[MIDDLE])),
    (294.12, IMG('carthage-houses.jpg', 'Houses of Roman Carthage', key='houses')),
    (299.0, IMG('orant.jpg', 'A woman praying · catacomb painting, Rome · 3rd century', key='orant')),
    (306.32, IMG('carthage-peacock.jpg', 'Floor mosaic, Carthage · Roman period', key='peacock')),
    (314.04, IMG('carthage-arches.jpg', 'Carthage · baths of the 2nd century', key='arches')),
    (322.64, IMG('crystal-bowl.jpg', 'Rock crystal bowl · Carthage · 3rd–5th century', key='crystal')),
    (331.66, NAME([('to teach in church', 3.4), ('to baptize', 5.0), ('to offer the eucharist', 6.2)], sub='not allowed to a woman, says Tertullian')),
    (339.64, NAME([('one God', 3.0), ('his Son Jesus Christ', 5.9), ('crucified, and risen', 8.0), ('who will come again', 10.2)])),
    (352.56, IMG('farm.jpg', 'Farm life · floor mosaic, Uthina, near Carthage · about 3rd century', key='farm')),
    (360.82, STRANDS(('Growth, as Tertullian describes it', [('seed', '', 0.9), ('shoot', '', 2.2), ('tree', '', 3.4), ('flower', '', 4.5), ('fruit', '', 5.6)]),
                     ('Righteousness', [('infancy', 'Law and prophets', 11.6), ('youth', 'the Gospel', 15.6), ('maturity', 'the Paraclete', 18.3)]))),
    (386.36, IMG('march.jpg', 'March · mosaic calendar, El Djem, Tunisia · 3rd century', key='march')),
    (392.0, IMG('africa-jug.jpg', 'Clay jug · about 220–250', key='jug')),
    (398.36, IMG('tomb-mosaic.jpg', 'Tomb mosaic of a Christian · Tabarka, Tunisia · 5th century', fit=(1.0, 1.05, 0.5))),
    (406.38, NAME([('Priscilla', 1.9)], sub='quoted in Carthage by Tertullian')),
    (410.56, QUOTECARD('Purity brings harmony, and the pure see visions, and when they bow their faces they hear clear voices, as saving as they are secret.', 'Priscilla', bg=DARK, width=1300)),
    (422.66, QUOTECARD('Do not hope to die in your beds, or in miscarriages, or in gentle fevers, but as martyrs, so that he may be glorified who suffered for you.',
                       'The Spirit, as Tertullian quotes it', bg=DARK, width=1300)),
    (434.88, IMG('daniel.jpg', 'Daniel among the lions · tomb mosaic, Tunisia · 5th century', key='daniel')),
    (441.32, IMG('carthage-path.jpg', 'A road among the ruins of Carthage', key='path')),
    (447.86, IMG('pudenziana.jpg', 'Christ before a city, perhaps the heavenly Jerusalem · mosaic, Rome · about 400', key='city')),
    (459.6, AREA(['Pepouza', 'Hierapolis', 'Aizanoi'], WEST, ((29.4, 38.5), 4.4), label_at={'Hierapolis': 0, 'Aizanoi': 0})),
    (463.72, IMG('canyon-river.jpg', 'Ulubey Canyon, in the country around Pepouza · modern photograph', key='river')),
    (474.84, IMG('phrygia-tree.jpg', 'Evening in Phrygia · modern photograph', key='tree')),
    (482.12, QUOTECARD('In the form of a woman, in a shining robe, Christ came to me. He put wisdom in me, and showed me that this place is holy, and that here Jerusalem comes down from heaven.',
                       'Priscilla or Quintilla', bg=DARK, width=1400)),
    (497.26, IMG('rossano-virgins.jpg', 'Women with lights, from a parable of Jesus · Rossano Gospels · 6th century', key='virgins')),
    (509.44, IMG('women-dura.jpg', 'Women with lights · church at Dura-Europos, Syria · about 240', key='dura')),
    (516.8, IMG('woman-scroll.jpg', 'A woman with a scroll · marble · about 400', key='scroll')),
    (522.72, QUOTECARD('There is neither male nor female.', 'Galatians 3:28', bg=DARK)),
    (528.08, QUOTECARD('I do not permit a woman to speak, or to have authority over a man.', 'Epiphanius, quoting Paul · 1 Timothy 2:12', bg=DARK)),
    (535.92, IMG('constantine.jpg', 'The emperor Constantine · marble · 4th century', key='constantine')),
    (543.82, AREA(['Pepouza'], WEST, ((29.8, 38.6), 8), region=('', (30.2, 38.75), 330), notes=[('Phrygia', (30.7, 39.0))])),
    (551.24, IMG('justinian.jpg', 'The emperor Justinian · mosaic, Ravenna · about 547', key='justinian')),
    (558.38, NAME([('Told by Procopius', 0.8)], sub='a historian bitterly hostile to Justinian')),
    (568.2, AREA(['Constantinople', 'Pepouza'], WEST, ((29.3, 39.6), 9), label_at={'Pepouza': 5.2})),
    (578.3, NAME([('Told from the bishop’s side', 0.9)], sub='Michael the Syrian, a chronicler of the 12th century')),
    (584.93, IMG('lions-marble.jpg', 'Another marble chest, cut from Phrygian stone · 2nd century', key='lions')),
    (591.94, QUOTECARD('Of Montanus and his women', 'Written on the chest, says Michael the Syrian', bg=DARK)),
    (596.06, IMG('canyon-river.jpg', 'Ulubey Canyon, in the country around Pepouza · modern photograph', key='river-2')),
    (604.2, QUOTECARD('Now the world is overthrown, and will perish.', 'The people of Pepouza', bg=DARK)),
    (610.4, END),
], DURATION)
