"""The YouTube text for each Short: python shorts_upload.py PICTURES_ROOT OUT.json
PICTURES_ROOT holds <film slug>/pictures.json for every film."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../Sandbox/Brief-Videos/shorts'))
import scripts
YT = {'find-them-a-place': 'QIkeIBm6LLM', 'the-stonemasons-prayer': '0BRynMZaJQ4', 'what-life-do-you-lead': 'J3tZ8phhnAI',
      'let-them-knock': 'MxrySA22M_4', 'like-a-lyre': '-UwJ9OMbDao', 'many-grains': 'ak6_UE8FXRs',
      'the-church-and-my-family': 'cGl6NlbZ75g', 'out-to-the-bread': 'fUMyaXXN8N4', 'taught-by-the-logos': '1uR-LBTrEJg',
      'the-wells': 'Q7m8F-EWSm0', 'a-portion-for-the-absent': 'dYfB1FXtx-g', 'called-by-one-name': 'Yb_bynat8SM',
      'psalms-at-the-ninth-hour': 'NTxhUmzEz3k', 'the-potters-songs': 'g6oaY7kbs4k', 'the-philosophers-cloak': 'ZvYspdV0THw'}
SAY = {  # in release order
    'when-a-bishop-was-told-to-sit-on-the-floor': 'What a handbook in third-century Syria told a bishop to do when someone old and poor came in and there was no seat.',
    'the-man-who-speaks-in-a-lost-gospel': 'In Matthew, the man with the withered hand says nothing. In a lost Gospel quoted by Jerome, he speaks.',
    'the-former-robber-who-would-not-judge': 'The monks of the Egyptian desert met to judge a man. Moses the Ethiopian came with a basket of sand.',
    'were-there-women-deacons-in-the-early-church': 'What the Didascalia, a handbook from third-century Syria, asked women deacons to do, and the reason it gave.',
    'three-hundred-beds-for-the-hungry': 'Famine at Edessa in the fourth century, and what Ephrem, a deacon who wrote hymns, did with the money of the rich.',
    'he-had-three-hours-to-choose': 'Caesarea in Palestine, about 260. A soldier named Marinus, a sword and a book.',
    'they-disagreed-about-easter-and-shared-the-bread': 'Polycarp and Anicetus, two leaders of the second-century church, could not agree about the day of Easter.',
    'the-potter-who-wrote-hymns': 'Simeon worked clay in a Syrian village around the year 500, and made up songs that a church still has in its books.',
    'why-did-christians-fast-on-wednesday': 'Victorinus, a third-century bishop in what is now Slovenia, explains it with the number four.',
    'the-women-who-went-down-to-the-harbor': 'Rome, probably in the year 250. Numeria and Candida cared for refugees, and a man named Celerinus asked that they be forgiven.',
    'what-would-a-christian-carve-on-a-ring': 'In Alexandria, around the year 200, people sealed wax and clay with their rings. Clement, a teacher, told Christians what to have carved on theirs.',
    'he-spoke-up-and-was-sentenced-to-death': 'Rome, in the middle of the second century. Lucius objects to a sentence, and is asked if he is a Christian too.',
    'what-did-early-christians-put-on-their-gravestones': 'Family tombs from third-century Phrygia, now in western Turkey, and the words cut on them.',
    'a-human-being-is-like-a-lyre': 'Montanus, Priscilla and Maximilla prophesied in the second century, in what is now western Turkey. These are some of their words.',
    'a-church-raised-money-to-bring-captives-home': 'About 253, raiders carried off Christians in Roman North Africa. The church at Carthage answered with money and a list of names.',
    'the-philosopher-and-the-old-man-by-the-sea': 'Justin went looking for God among the philosophers. Then, he tells us, he met an old man by the sea.',
    'what-if-you-missed-communion': 'Around the year 155, Justin told the emperor how Christians worshiped on Sunday, and what the deacons did for those who were not there.',
    'who-was-allowed-to-take-communion': 'Around the year 155, Justin described how a person came to share the bread and wine: prayer and fasting, the water, and a way of life.',
    'would-they-take-him-back': 'Alexandria, around 250. Serapion sacrificed to the gods, and begged to be forgiven. Dionysius, his bishop, tells what happened one night.',
}
EXTRA = {'taught-by-the-logos': 'The silver ring with the fish is in the J. Paul Getty Museum, 84.AN.1.65: www.getty.edu/art/collection/object/103YKS. Its black-and-white photograph is tinted and set on a plain background.\nThe gold ring with Eros is in the Art Institute of Chicago, 2013.1105: www.artic.edu/artworks/203700',
         'the-church-and-my-family': 'Two of the gravestones are from W. M. Calder, Monumenta Asiae Minoris Antiqua I (1928), in the public domain in the United States.',
         'the-potters-songs': 'The quoted words of the potter’s song are in Peter Meditz’s English (1995), from Sebastian Euringer’s German (1913): www.voskrese.info/spl/toep.html'}


def main(root, out):
    rows, shorts = [], {x['slug']: x for x in scripts.SHORTS}
    assert set(shorts) == set(SAY)
    for key, say in SAY.items():
        x = shorts[key]
        slug, film, _ = scripts.F[x['film']]; free, seen = [], set()
        for s in x['shots']:
            e, n = s[1].split('/')
            if s[1] in seen or e == 'word':
                continue
            seen.add(s[1]); p = json.load(open(f'{root}/{e}/pictures.json')).get(n + '.jpg')
            if p is None:
                assert s[1] in ('taught-by-the-logos/eros-ring', 'taught-by-the-logos/fish-ring'); continue  # CC0, credited in EXTRA
            c = p['credit']
            if re.search(r'CC BY', c):
                free.append(f"{p['caption'].rstrip('.')}. {c.replace('Photo: ', '')}. {re.sub(r'^https?://(www[.])?', '', p['source'])}")
        d = [say, f'The whole story is in our film “{film}”: https://youtu.be/{YT[slug]}',
             'Explore the Church Family Tree: https://www.churchfamilytree.com',
             f'Sources and picture details: https://www.churchfamilytree.com/video/{slug}']
        if slug in EXTRA and (slug != 'taught-by-the-logos' or any('-ring' in p for p in seen)):
            d.append(EXTRA[slug])
        if key == 'what-if-you-missed-communion':  # a picture from another film
            d.append('The page of the Gospel of John is Papyrus 90, from Oxyrhynchus in Egypt, late 2nd century, now in Oxford.')
        d.append('No picture was made by AI. Pictures are cropped and move on screen.')
        if free:
            d.append('Photographs under Creative Commons licenses:\n' + '\n'.join(free) + '\nLicenses: creativecommons.org/licenses')
        d.append(('Other pictures' if free else 'The pictures') + ' are in the public domain, CC0, or without known restrictions.')
        d.append('#Shorts #ChurchHistory #EarlyChristianity')
        rows.append(dict(slug=x['slug'], title=x['title'].strip('“”'), film=film, film_url='https://youtu.be/' + YT[slug], description='\n\n'.join(d)))
        assert len(x['title']) <= 100 and len(rows[-1]['description']) < 5000 and '<' not in rows[-1]['description']
    json.dump(rows, open(out, 'w'), ensure_ascii=False, indent=1)


main(*sys.argv[1:3])
