from briefvideo import *

SERIES = 'The Potters’ Songs'
AUDIO = 'Sandbox/Brief-Videos/episodes/the-potters-songs/audio/the-potters-songs.mp3'
DURATION = 665.3

map_region(5, 50, 27, 46, 12600)
CITY.update({
    'Antioch': (36.16, 36.2), 'Serugh': (38.42, 36.98), 'Edessa': (38.79, 37.15), 'Amida': (40.23, 37.91),
    'Constantinople': (28.97, 41.01), 'Chalcedon': (29.03, 40.98), 'Alexandria': (29.9, 31.2), 'Rome': (12.5, 41.9),
    'Cyprus': (33.2, 35.05), 'Qenneshre': (38.03, 36.83), 'St Simeon’s': (36.84, 36.33), 'Resafa': (38.76, 35.63),
})
NOW = {'Antioch': 'now Antakya, Turkey', 'Serugh': 'now Suruç, Turkey', 'Edessa': 'now Şanlıurfa, Turkey',
       'Amida': 'now Diyarbakır, Turkey', 'Constantinople': 'now Istanbul', 'Chalcedon': 'now Kadıköy, Istanbul',
       'Resafa': 'in Syria', 'St Simeon’s': 'in Syria', 'Qenneshre': 'likely site, Syria'}
SEA_NOTE = ('Mediterranean Sea', (30.5, 34.2))
EUPHRATES, TIGRIS = ('Euphrates', (38.9, 35.35)), ('Tigris', (43.2, 36.6))
WIDE = ((33.5, 37.2), 33)

timeline([
    (0.0, OPENING(IMG('serjilla.jpg', '', key='serjilla'), 'The Potters’ Songs', 'Syriac Orthodox Christianity, 451–636')),
    (4.96, IMG('potter-wheel.jpg', 'A potter at his wheel · Jerusalem, 1920–23', key='potter-wheel')),
    (9.04, PLACES(['Antioch', 'Serugh', 'Constantinople'], (WIDE, ((37.3, 36.6), 8.5)),
                  label_at={'Constantinople': 0, 'Antioch': 0.2, 'Serugh': 1.6}, now=NOW,
                  notes=[SEA_NOTE, ('Euphrates', (39.6, 35.45))])),
    (13.86, IMG('potter-shop.jpg', 'Shaping jars on the wheel · Jerusalem, 1920–23', key='potter-shop')),
    (17.72, NAME([('The wise men', 2.0), ('the cave', 5.2), ('the child', 6.8)], sub='a Christmas song by Simeon the Potter')),
    (25.84, QUOTECARD('…him, who had shaped Adam with his hands, who had become a suckling after his own will.',
                      'Simeon the Potter', bg=(26, 24, 22), width=1200)),
    (33.1, IMG('adam.jpg', 'Adam and Eve · church floor, northern Syria · about 500', key='adam')),
    (36.98, IMG('potter-shop.jpg', 'Shaping jars on the wheel · Jerusalem, 1920–23', key='potter-hands')),
    (46.32, IMG('ascension.jpg', 'Mary, at the Ascension · Rabbula Gospels · Syriac, dated 586', key='mary')),
    (51.76, PLACES(['Constantinople', 'Antioch', 'Edessa', 'Amida'], (WIDE, ((39.0, 36.7), 11.5)),
                   label_at={'Constantinople': 0, 'Antioch': 1.2, 'Edessa': 3.0, 'Amida': 3.4}, below=('Edessa',),
                   now=NOW, notes=[SEA_NOTE, EUPHRATES, TIGRIS])),
    (58.62, IMG('edessa-411.jpg', 'Syriac writing · copied at Edessa, 411', key='edessa-411')),
    (64.62, IMG('hah.jpg', 'Church of the Mother of God, Hah, Tur Abdin · photographed 1909', key='hah')),
    (69.26, IMG('antioch-1900s.jpg', 'Antioch · early 1900s', key='antioch')),
    (78.48, IMG('mardinchurch.jpg', 'Syriac Orthodox church, Mardin area · modern photograph', key='mardinchurch')),
    (83.06, IMG('aleppo.jpg', 'Syriac Orthodox church, Aleppo · modern photograph', key='aleppo')),
    (89.24, IMG('amida-bible.jpg', 'A Syriac Bible · copied at Amida, 464', key='amida-bible')),
    (99.4, IMG('rabbula-women.jpg', 'Women at the cross · Rabbula Gospels · Syriac, dated 586', fit=(0.92, 1.0, 0.3))),
    (106.74, END),
], DURATION)
