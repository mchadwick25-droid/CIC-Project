from briefvideo import *

SERIES = 'The Philosopher’s Cloak'
AUDIO = 'Sandbox/Brief-Videos/episodes/the-philosophers-cloak/audio/the-philosophers-cloak.mp3'
DURATION = 568.0
END_NOTE = 'Credits are in the description · sources are in the reference document'

map_region(4, 50, 27, 48, 12600)
CITY.update({'Rome': (12.5, 41.9), 'Flavia Neapolis': (35.26, 32.22), 'Jerusalem': (35.23, 31.78)})
NOW = {'Rome': 'Italy', 'Flavia Neapolis': 'now Nablus', 'Jerusalem': ''}
SEA_NAME = ('Mediterranean Sea', (33.6, 32.6))
MIDDLE = ('Mediterranean Sea', (19.5, 34.6))
DARK = (30, 25, 20)


def CARD(text, src, width=1200):
    return QUOTECARD(text, src, bg=DARK, width=width)


def WORDS(items, sub=None):
    return NAME(items, sub=sub, bg=DARK)


timeline([
    (0.0, OPENING(IMG('seated.jpg', '', key='opening'), 'The Philosopher’s Cloak', 'Justin, called Justin Martyr, from Flavia Neapolis to Rome')),
    (5.3, WORDS([('“Philosopher, good day!”', 0)])),
    (8.0, IMG('cloak.jpg', 'A philosopher in his cloak, probably · bronze, found in Asia Minor · about 150 BC–AD 200', fit=(1.0, 1.07, 0.5))),
    (18.3, WORDS([('“And who are you, most excellent of mortals?”', 0)], sub='Justin')),
    (22.35, IMG('homer.jpg', 'The poet Homer, with the Muse Calliope · Roman mosaic, Vichten, Luxembourg · about 240', key='homer')),
    (25.85, WORDS([('Trypho', 0.6)], sub='a Jew, a refugee from the war in Judaea')),
    (29.7, IMG('letter.jpg', 'A letter in Hebrew from the leader of the revolt, called Bar Kokhba · Judaea · 132–135', key='letter')),
    (34.6, IMG('corinth.jpg', 'Corinth, in Greece · in the book, Trypho is living mostly there', key='corinth')),
    (39.35, IMG('dialogue.jpg', 'The opening of Justin’s book, the Dialogue with Trypho · Greek and Latin · printed 1742', key='dialogue')),
    (53.4, IMG('justin.jpg', 'Later imagining · Justin · engraving in a book by André Thevet, Paris · 1584', fit=(1.0, 1.06, 0.4))),
    (58.4, PLACES(['Flavia Neapolis', 'Jerusalem'], (((34.2, 32.4), 9), ((34.6, 32.2), 5.5)), now=NOW, label_at={'Jerusalem': 1.6}, below=('Jerusalem',), notes=[SEA_NAME])),
    (63.6, IMG('gerizim.jpg', 'Mount Gerizim, above Nablus · early photograph', key='gerizim')),
    (66.5, IMG('academy.jpg', 'Philosophers in talk, perhaps Plato and his school · mosaic from near Pompeii · 1st century BC', key='academy')),
    (72.95, IMG('chrysippus.jpg', 'Chrysippus, a great Stoic teacher of earlier times · marble, Roman copy · 1st century', fit=(1.0, 1.07, 0.5))),
    (79.0, IMG('coin.jpg', 'Silver coin of the emperor Hadrian · 134–138', key='coin')),
    (84.4, IMG('philosopher.jpg', 'A philosopher whose name is lost · marble, Roman · 1st–2nd century', fit=(1.0, 1.07, 0.5))),
    (88.05, IMG('euterpe.jpg', 'Music · the Muse Euterpe with her pipes · Roman mosaic · about 240', key='euterpe')),
    (91.2, IMG('urania.jpg', 'Astronomy · the Muse Urania · Roman mosaic · about 240', key='urania')),
    (93.25, IMG('muses.jpg', 'The nine Muses · Roman mosaic, Vichten, Luxembourg · about 240', key='muses')),
    (96.0, IMG('plato.jpg', 'Plato · marble, Roman copy of a Greek portrait', fit=(1.0, 1.07, 0.5))),
    (102.15, CARD('I was so foolish that I expected to look upon God at once.', 'Justin')),
    (108.05, IMG('field.jpg', 'Fields beside the Mediterranean, in Galilee · modern photograph · Justin does not say which sea', key='field')),
    (116.1, IMG('shore.jpg', 'The Mediterranean shore, in Galilee · modern photograph', key='shore')),
    (127.5, IMG('beach.jpg', 'The Mediterranean at Caesarea, Judaea · modern photograph', key='beach')),
    (135.35, IMG('dura-reader.jpg', 'A man reading a scroll · Jewish wall painting, synagogue at Dura-Europos, Syria · about 245', key='dura')),
    (142.5, IMG('scroll.jpg', 'The prophet Isaiah, in Hebrew · Jewish scroll from Qumran, Judaea · about 125 BC', key='scroll')),
    (148.0, IMG('sun.jpg', 'Sun over the sea at Caesarea · modern photograph', key='sun')),
    (157.95, CARD('At once a fire was lit in my soul, and a love took hold of me, for the prophets, and for those who are friends of Christ.', 'Justin')),
    (169.1, IMG('reader.jpg', 'A reader dressed as a philosopher · early Christian stone coffin, Rome · about 270', key='reader')),
    (175.1, WORDS([('“That is how I am a philosopher, and why.”', 0)], sub='Justin')),
    (179.6, IMG('apology2.jpg', 'Another of Justin’s books, his Second Apology · Greek and Latin · printed 1742', key='apology2')),
    (185.65, IMG('street.jpg', 'A Roman street of shops and homes · Ostia, the port of Rome · 2nd century', key='street')),
    (195.2, WORDS([('Would anyone who lived for pleasure', 0), ('welcome death?', 3.1)])),
    (200.2, IMG('colonnade.jpg', 'A colonnade of Justin’s century · Apamea, Syria', key='colonnade')),
    (207.3, IMG('plato.jpg', 'Plato · marble, Roman copy of a Greek portrait', key='plato-2')),
    (211.35, CARD('You have listened to an empty rumour, and made up a Christ for yourselves.', 'Trypho')),
    (216.3, IMG('draped.jpg', 'A seated man in a cloak · marble, Roman · 1st century BC', key='draped')),
    (223.65, IMG('corinth.jpg', 'Corinth, in Greece · temple built about 700 years before Justin', key='corinth-2')),
    (227.5, IMG('shepherd.jpg', 'Christ as a shepherd · early Christian stone coffin, Rome · about 270', key='shepherd')),
    (235.8, IMG('gold-glass.jpg', 'Jewish glass, with Torah ark, menorah and shofar in gold · Roman · 300–350', fit=(1.0, 1.08, 0.5))),
    (245.0, WORDS([('the Sabbath', 0), ('the feasts', 1.4), ('circumcision', 2.6)], sub='what God had commanded')),
    (249.9, IMG('scroll.jpg', 'The prophet Isaiah, in Hebrew · Jewish scroll from Qumran, Judaea · about 125 BC', key='scroll-2')),
    (258.3, WORDS([('“young woman”', 0)], sub='In Isaiah’s Hebrew the word is almah')),
    (263.0, IMG('bar-kokhba.jpg', 'Jewish coin of the revolt · bronze · 132–135', key='bar-kokhba')),
    (267.4, IMG('arch.jpg', 'An arch of the Roman city that Hadrian built over Jerusalem · photograph, 1864', key='arch')),
    (274.95, CARD('You killed the Just One, and his prophets before him.', 'Justin to Trypho, in the book')),
    (280.15, IMG('pilate.jpg', 'Stone with the name of Pontius Pilate, the Roman governor · Caesarea · 26–36', key='pilate')),
    (287.8, CARD('…are in your Scriptures, or rather, not yours, but ours. For we believe them, and you read them and do not understand.', 'Justin to Trypho, of the prophets')),
    (300.95, WORDS([('“What? Are you Israel?”', 0)], sub='Trypho')),
    (310.1, WORDS([('“my brothers”', 0)], sub='Justin, of the Jews')),
    (313.35, IMG('reader.jpg', 'A woman praying · early Christian stone coffin, Rome · about 270', key='orant')),
    (319.5, IMG('ship.jpg', 'Travellers on a Roman ship · mosaic from Veii, near Rome · 3rd–4th century', key='ship')),
    (328.4, IMG('ship.jpg', 'Travellers on a Roman ship · mosaic from Veii, near Rome · 3rd–4th century', key='ship-2')),
    (332.9, IMG('sun.jpg', 'Sun over the sea at Caesarea · modern photograph', key='sun-2')),
    (339.75, PLACES(['Flavia Neapolis', 'Rome'], (((26, 37), 35), ((24, 37.4), 33)), now=NOW, label_at={'Rome': 0.3, 'Flavia Neapolis': 0}, notes=[MIDDLE])),
    (343.35, IMG('sages.jpg', 'A bathhouse · Baths of the Seven Sages, Ostia, the port of Rome · 2nd century', key='sages')),
    (349.4, CARD('Everyone who can speak the truth and does not will be judged by God.', 'Justin')),
    (357.45, WORDS([('Tatian', 0.6)])),
    (360.1, IMG('philosophers.jpg', 'Socrates and other Greek philosophers · marble, Roman copies', key='philosophers')),
    (364.5, WORDS([('“the most admirable Justin”', 0.4)], sub='Tatian')),
    (367.2, IMG('pantheon.jpg', 'The Pantheon, a temple in Rome · rebuilt about 125', key='pantheon')),
    (370.7, WORDS([('Crescens', 0.6)], sub='a philosopher in Rome')),
    (375.55, IMG('forum.jpg', 'The Roman Forum, Rome · modern photograph', key='forum-2')),
    (380.3, WORDS([('φιλόσοφος · lover of wisdom', 0.4), ('φιλόψοφος · lover of noise', 5.6)], sub='Justin’s joke, in Greek')),
    (393.55, IMG('antoninus.jpg', 'The emperor Antoninus Pius · marble · about 138–161', fit=(1.0, 1.06, 0.5))),
    (398.6, IMG('sons.jpg', 'His adopted sons, Lucius Verus and Marcus Aurelius · marble · 2nd century', key='sons')),
    (404.7, WORDS([('“and I am one of them”', 0)], sub='Justin, to the emperor')),
    (407.1, IMG('apology1.jpg', 'Justin’s letter to the emperor, now called his First Apology · Greek and Latin · printed 1742', key='apology1')),
    (415.7, WORDS([('“You can kill us,', 0), ('but you cannot harm us.”', 1.7)], sub='Justin, to the emperor')),
    (419.4, IMG('antoninus.jpg', '', key='antoninus-2')),
    (421.6, IMG('socrates.jpg', 'Socrates · marble, Roman copy of a Greek portrait', fit=(1.0, 1.07, 0.5))),
    (427.35, WORDS([('logos', 2.4), ('“word” and “reason”', 3.9)], sub='λόγος')),
    (434.05, IMG('field.jpg', 'Fields beside the Mediterranean, in Galilee · modern photograph', key='field-2')),
    (441.5, IMG('teacher.jpg', 'Christ as a teacher, with his apostles · wall painting, Catacomb of Domitilla, Rome · 4th century', key='teacher')),
    (446.75, IMG('sowing.jpg', 'Sowing and ploughing · Roman mosaic of the farming year, Gaul · about 200–225', key='sowing')),
    (453.3, IMG('author.jpg', 'The philosopher Metrodorus · Roman mosaic of Greek authors, Autun, Gaul · about 200', key='author')),
    (461.6, WORDS([('Abraham', 0.1), ('Socrates', 1.7)], sub='All who had lived by the Word were Christians, Justin wrote')),
    (467.7, CARD('Whatever has been said well by anyone belongs to us Christians.', 'Justin')),
    (472.55, IMG('shepherd.jpg', 'Christ as a shepherd · early Christian stone coffin, Rome · about 270', key='shepherd-2')),
    (481.5, IMG('plato.jpg', 'Plato · marble, Roman copy of a Greek portrait', key='plato-3')),
    (488.6, CARD('I pray, and I strive with all my strength, to be found a Christian.', 'Justin')),
    (495.4, IMG('forum.jpg', 'The Roman Forum, Rome · modern photograph', key='forum')),
    (502.6, IMG('sacrifice.jpg', 'Romans bringing animals to sacrifice · marble relief · 1st century', key='sacrifice')),
    (507.05, IMG('carthage.jpg', 'Carthage, Tertullian’s city, in North Africa · baths of Justin’s time · 145–162', key='carthage')),
    (516.85, IMG('shepherd.jpg', 'A baptism · early Christian stone coffin, Rome · about 270', key='baptism')),
    (520.6, IMG('fish.jpg', 'Bread and a fish · wall painting, Catacomb of Callistus, Rome · about 200', key='fish')),
    (526.4, IMG('statues.jpg', 'How later Christians carved that claim · “Church”, crowned, and “Synagogue”, blindfolded · Strasbourg, about 1230', fit=(1.0, 1.06, 0.3))),
    (536.2, IMG('apology2-end.jpg', 'The end of Justin’s Second Apology · Greek and Latin · printed 1742', key='apology2-end')),
    (546.2, IMG('gerizim.jpg', 'Mount Gerizim, above Nablus · early photograph', key='gerizim-2')),
    (553.35, CARD('…in a way worthy of piety and of philosophy.', 'Justin')),
    (562.2, END),
], DURATION)
