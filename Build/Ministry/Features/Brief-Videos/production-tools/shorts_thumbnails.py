"""A vertical thumbnail for each Short, with its own title: python shorts_thumbnails.py UPLOAD.json OUT_FOLDER"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../Sandbox/Brief-Videos/shorts'))
from PIL import Image, ImageDraw
import scripts, shorts as s
PICK = {  # the shot to use, counted from 0, and its framing
    'when-a-bishop-was-told-to-sit-on-the-floor': (0, (.5, .3, .95)), 'the-man-who-speaks-in-a-lost-gospel': (0, (.5, .45, 1)),
    'the-former-robber-who-would-not-judge': (2, (.5, .5, 1)), 'were-there-women-deacons-in-the-early-church': (0, (.52, .42, .85)),
    'three-hundred-beds-for-the-hungry': (2, (.45, .5, .95)), 'he-had-three-hours-to-choose': (0, (.58, .42, .9)),
    'they-disagreed-about-easter-and-shared-the-bread': (3, (.5, .5, 1)), 'the-potter-who-wrote-hymns': (0, (.52, .35, .85)),
    'why-did-christians-fast-on-wednesday': (8, (.5, .5, 1)), 'the-women-who-went-down-to-the-harbor': (8, (.5, .5, .8)),
    'what-would-a-christian-carve-on-a-ring': (0, (.51, .49, .74)), 'he-spoke-up-and-was-sentenced-to-death': (7, (.5, .24, .75)),
    'what-did-early-christians-put-on-their-gravestones': (1, (.5, .3, .9)), 'a-human-being-is-like-a-lyre': (0, (.55, .45, .9)),
    'a-church-raised-money-to-bring-captives-home': (0, (.45, .5, 1)), 'the-philosopher-and-the-old-man-by-the-sea': (0, (.5, .27, .95)),
    'what-if-you-missed-communion': (6, (.52, .3, 1)), 'who-was-allowed-to-take-communion': (0, (.5, .36, .9)),
    'would-they-take-him-back': (0, (.5, .3, .95))}


def best(title):
    """The size and line breaks, up to three lines, that fill the width most evenly."""
    words, found = title.split(), []
    for size in (128, 120, 112, 106):
        f = s.font(s.SERIF, size, 640)
        for a in range(1, len(words)):
            for b in [*range(a + 1, len(words)), len(words)]:
                lines = [' '.join(q) for q in (words[:a], words[a:b], words[b:]) if q]
                w = [f.getlength(q) for q in lines]
                if max(w) <= 940:
                    found.append(((max(w) - min(w)) + (128 - size) * 9, size, lines))
    return min(found)[1:]


up, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); plain = lambda t: t.strip('“”').replace('“', '').replace('”', '')
by = {plain(x['title']): x for x in scripts.SHORTS}
for i, r in enumerate(json.load(open(up)), 1):
    x = by[plain(r['title'])]; k, f = PICK[x['slug']]
    fr = Image.new('RGB', (s.W, s.H), s.GROUND); fr.paste(s.framed(x['shots'][k][1], f, f, 0), (0, 0), s.fade_mask())
    lay = Image.new('RGBA', (s.W, s.H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    size, lines = best(x['title']); ft = s.font(s.SERIF, size, 640); y = 1290
    for line in lines:
        s.shadowed(d, (s.LEFT, y), line, ft, s.INK); y += int(size * 1.06)
    lay.alpha_composite(s.logo(), (s.LEFT - 4, y - 30)); s.shadowed(d, (s.LEFT + 72, y + 16), 'Church Family Tree', s.font(s.SANS, 38), s.QUOTE)
    Image.alpha_composite(fr.convert('RGBA'), lay).convert('RGB').save(f"{out}/{i:02}-{r['slug']}-thumbnail.jpg", quality=92); print(i, x['title'], y)
