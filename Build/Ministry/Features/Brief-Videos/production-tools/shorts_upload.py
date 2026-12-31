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
SAY = [
    'What a bishop in third-century Syria was told to do when a poor person came in and there was no seat.',
    'In Matthew the man with the withered hand says nothing. In a lost Gospel quoted by Jerome, he speaks.',
    'Rome, in the middle of the second century: Lucius objects to a sentence of death, and is asked if he is a Christian too.',
    'Rome, probably in 250: Numeria and Candida had given way under persecution. Could the church take them back?',
    'Priscilla and Maximilla prophesied in second-century Phrygia. Most of what they said, we know from Christians who wrote it down to refute it.',
    'About 253, raiders carried off Christians in Numidia. The church at Carthage collected money to buy them back, and sent every giver’s name.',
    'What a third-century Syrian handbook, the Didascalia, asked women deacons to do, and what it would not let women do.',
    'Family gravestones from third-century Phrygia, in what is now western Turkey, and the words Christians had cut on them.',
    'The bishop Victorinus, in what is now Slovenia, explains the Wednesday fast by the number four.',
    'Clement of Alexandria, about 200, on what a Christian might have carved on a ring.',
    'About 260, at Caesarea in Palestine, a soldier named Marinus is given three hours to decide.',
    'Polycarp and Anicetus kept Easter on different days, and neither could persuade the other.',
    'Famine at Edessa in the fourth century, and what Ephrem did with the money of the rich, as Palladius tells it.',
    'The monks of the Egyptian desert met to judge a man. Moses the Ethiopian came with a basket of sand.',
    'Simeon the potter made up songs in a Syrian village around the year 500. Hymns on his pattern are still in the Syriac Orthodox Church’s books.',
    'Justin tried one philosopher after another. Then, he says, he met an old man by the sea.',
]
EXTRA = {'the-church-and-my-family': 'Three of the gravestones are from W. M. Calder, Monumenta Asiae Minoris Antiqua I (1928), in the public domain in the United States.',
         'the-potters-songs': 'The words of the potter’s song are in Peter Meditz’s English (1995), from Sebastian Euringer’s German (1913): www.voskrese.info/spl/toep.html'}


def main(root, out):
    rows = []
    for x, say in zip(scripts.SHORTS, SAY, strict=True):
        slug, film, _ = scripts.F[x['film']]; free, seen = [], set()
        for s in x['shots']:
            e, n = s[1].split('/')
            if s[1] in seen:
                continue
            seen.add(s[1]); p = json.load(open(f'{root}/{e}/pictures.json'))[n + '.jpg']; c = p['credit']
            if re.search(r'CC BY', c):
                free.append(f"{p['caption'].rstrip('.')}. {c.replace('Photo: ', '')}. {re.sub(r'^https?://(www[.])?', '', p['source'])}")
        d = [say, f'The whole story is in our film “{film}”: https://youtu.be/{YT[slug]}',
             f'Sources and picture details: https://www.churchfamilytree.com/video/{slug}']
        if slug in EXTRA:
            d.append(EXTRA[slug])
        d.append('No picture was made by AI. Pictures are cropped and move on screen.')
        if free:
            d.append('Photographs under Creative Commons licenses:\n' + '\n'.join(free) + '\nLicenses: creativecommons.org/licenses')
        d.append('Other pictures are in the public domain, CC0, or without known restrictions.')
        d.append('#Shorts #ChurchHistory #EarlyChristianity')
        rows.append(dict(slug=x['slug'], title=x['title'], film=film, film_url='https://youtu.be/' + YT[slug], description='\n\n'.join(d)))
        assert len(x['title']) <= 100 and len(rows[-1]['description']) < 5000 and '<' not in rows[-1]['description']
    json.dump(rows, open(out, 'w'), ensure_ascii=False, indent=1)


main(*sys.argv[1:3])
