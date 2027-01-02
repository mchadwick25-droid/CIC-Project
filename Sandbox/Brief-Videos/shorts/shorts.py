"""Vertical Shorts, 1080 by 1920, from the films' pictures and scripts.py.

python shorts.py --list
python shorts.py <slug> --frames OUT_FOLDER              one still per shot
python shorts.py <slug> OUT.mp4 [--audio X.mp3 --words words.json] [--fps N] [--scale S]
Without audio, the timing is an estimate from the length of the words.
"""
import argparse, difflib, json, os, re, subprocess
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import scripts

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
W, H, PIC = 1080, 1920, 1300
GROUND, INK, QUOTE, MUTED = (20, 17, 13), (246, 240, 228), (240, 200, 122), (206, 196, 178)
LEFT, MEASURE, TOP = 70, 850, 1165
XF, TAIL, CARD = 0.45, 0.9, 4.0
TITLE_FOR = 4.0
CHARS_PER_SECOND, PARAGRAPH_PAUSE = 15.2, 0.45
SERIF = os.path.join(BASE, 'assets', 'EBGaramond[wght].ttf')
SANS = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'


@lru_cache(None)
def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        f.set_variation_by_axes([weight])
    return f


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def picture_path(ref):
    episode, name = ref.split('/')
    for folder in (os.path.join(HERE, 'pictures', episode), os.path.join(BASE, 'episodes', episode, 'pictures')):
        p = os.path.join(folder, name + '.jpg')
        if os.path.exists(p):
            return p
    raise FileNotFoundError(ref)


def inside(x, y, cw, ch, w, h):
    return max(x, 0), max(y, 0), min(x + cw, w), min(y + ch, h)


@lru_cache(12)
def picture(ref):
    if ref.startswith('word/'):
        im = Image.new('RGB', (W, PIC), (30, 25, 19)); word = ref[5:]; size = 210
        while font(SERIF, size, 500).getlength(word) > 880:
            size -= 6
        ImageDraw.Draw(im).text((W / 2, 610), word, font=font(SERIF, size, 500), fill=(232, 222, 202), anchor='mm')
        return im
    return Image.open(picture_path(ref)).convert('RGB')


@lru_cache(12)
def blurred(ref):
    src = picture(ref)
    w, h = src.size
    cw = min(w, h * W / PIC); ch = cw * PIC / W
    box = inside((w - cw) / 2, (h - ch) / 2, cw, ch, w, h)
    bg = src.resize((W // 4, PIC // 4), Image.LANCZOS, box=box).filter(ImageFilter.GaussianBlur(14)).resize((W, PIC))
    return Image.blend(bg, Image.new('RGB', bg.size, (10, 9, 8)), 0.55)


@lru_cache(None)
def fade_mask():
    m = Image.new('L', (1, PIC), 255)
    start = PIC - 340
    for y in range(start, PIC):
        m.putpixel((0, y), int(255 * (1 - ease((y - start) / 300))))
    return m.resize((W, PIC))


def framed(ref, a, b, t):
    src = picture(ref); w, h = src.size
    if a == scripts.WHOLE:
        z = 0.94 + 0.05 * t; fr = blurred(ref).copy()
        s = min(W * z / w, 900 * z / h); size = (int(w * s), int(h * s))
        fr.paste(src.resize(size, Image.LANCZOS), ((W - size[0]) // 2, 560 - size[1] // 2))
        return fr
    u = t * 0.7 + ease(t) * 0.3
    cx, cy, z = (p + (q - p) * u for p, q in zip(a, b))
    cw = min(w, h * W / PIC) * z; ch = cw * PIC / W
    x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    return src.resize((W, PIC), Image.LANCZOS, box=inside(x, y, cw, ch, w, h))


@lru_cache(None)
def width(f, txt):
    return f.getlength(txt)


def wrap(words, f, measure):
    lines, cur = [], []
    for w in words:
        if cur and width(f, ' '.join(cur + [w])) > measure:
            lines.append(cur); cur = [w]
        else:
            cur = cur + [w]
    return lines + [cur]


def balanced(txt, f, measure):
    words = txt.split(); n = len(wrap(words, f, measure)); m = measure
    while m > measure * 0.5 and len(wrap(words, f, m - 10)) == n:
        m -= 10
    return [' '.join(x) for x in wrap(words, f, m)]


def short(slug):
    return next(s for s in scripts.SHORTS if s['slug'] == slug)


def tokens(s):
    """[(word, shot, opens a paragraph, inside a quotation)]"""
    out, quote = [], False
    for k, shot in enumerate(s['shots']):
        for w in shot[0].split():
            para = w.startswith('¶'); w = w.lstrip('¶')
            quote = quote or '“' in w
            out.append((w, k, para, quote))
            if '”' in w:
                quote = False
    return out


def estimated(tok):
    t, times = 0.25, []
    for i, (w, _, para, _) in enumerate(tok):
        if para and i:
            t += PARAGRAPH_PAUSE
        d = (len(w) + 1) / CHARS_PER_SECOND * 0.93
        times.append((t, t + d)); t += d
        t += 0.28 if re.search(r'[.?!][”’]?$', w) else 0.12 if re.search(r'[,:;][”’]?$', w) else 0
    return times


def heard(tok, words):
    """Times of the script's words, matched to the words heard in the recording."""
    norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
    a, b = [norm(t[0]) for t in tok], [norm(w[2]) for w in words]
    times = [None] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n):
            times[i + k] = (words[j + k][0], words[j + k][1])
    i = 0
    while i < len(times):
        if times[i] is None:
            j = i
            while j < len(times) and times[j] is None:
                j += 1
            lo = times[i - 1][1] if i else 0.0
            hi = times[j][0] if j < len(times) else words[-1][1]
            for k in range(i, j):
                times[k] = (lo + (hi - lo) * (k - i) / (j - i), lo + (hi - lo) * (k - i + 1) / (j - i))
            i = j
        i += 1
    return times


def cues(tok, times):
    """Caption groups of up to three lines, breaking at sentences and clauses."""
    f = font(SERIF, 70, 540); groups, cur = [], []
    fits = lambda idx: len(wrap([tok[i][0] for i in idx], f, MEASURE)) <= 3
    for i in range(len(tok)):
        if cur and not fits(cur + [i]):
            stops = [k for k in range(2, len(cur)) if re.search(r'[,:;][”’]?$', tok[cur[k]][0])]
            cut = max((k for k in stops if k - 1 not in stops and k - 2 not in stops), default=None)
            if cut is not None and cut < len(cur) - 1:
                groups.append(cur[:cut + 1]); cur = cur[cut + 1:]
            else:
                groups.append(cur); cur = []
        cur.append(i)
        ends = re.search(r'[.?!][”’]?$', tok[i][0])
        if ends and (len(cur) >= 5 or i + 1 == len(tok) or tok[i + 1][2]):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    for n in range(1, len(groups)):
        if len(groups[n]) < 3 and len(groups[n - 1]) > 6 and not tok[groups[n][0]][2]:
            both = groups[n - 1] + groups[n]; half = len(both) // 2 + 1
            groups[n - 1], groups[n] = both[:half], both[half:]
    out = []
    for n, g in enumerate(groups):
        end = times[groups[n + 1][0]][0] - 0.08 if n + 1 < len(groups) else times[g[-1]][1] + TAIL
        out.append((times[g[0]][0] - 0.08, end, g))
    return out


def shadowed(d, xy, txt, f, fill, a=255, anchor='ls'):
    d.text((xy[0] + 2, xy[1] + 3), txt, font=f, fill=(0, 0, 0, int(a * 0.6)), anchor=anchor)
    d.text(xy, txt, font=f, fill=fill + (int(a),), anchor=anchor)


class Film:
    def __init__(self, slug, words=None):
        self.s = short(slug); self.tok = tokens(self.s)
        self.times = heard(self.tok, words) if words else estimated(self.tok)
        self.voice_end = self.times[-1][1]
        self.end = self.voice_end + TAIL + CARD
        first = {}
        for i, t in enumerate(self.tok):
            first.setdefault(t[1], self.times[i][0])
        self.starts = [0.0] + [max(first[k] - 0.15, 0) for k in range(1, len(self.s['shots']))]
        self.cues = cues(self.tok, self.times)
        self.opening = self.s.get('opening')  # seconds of large title before the captions; 0 is the whole first caption
        if self.opening is not None:
            a, b, g = self.cues[0]; self.opening = self.opening or b
            self.cues[0] = (max(a, self.opening), b, g)

    def shot(self, k, t):
        s = self.s['shots'][k]
        a = self.starts[k]; b = self.starts[k + 1] if k + 1 < len(self.starts) else self.voice_end + TAIL
        a2 = s[3] if len(s) > 3 else (.5, .5, 1)
        b2 = s[4] if len(s) > 4 else a2
        return framed(s[1], a2, b2, max(0, min(1, (t - a + XF) / (b - a + 2 * XF))))

    def frame(self, t):
        k = max(i for i, s in enumerate(self.starts) if s <= t)
        pic = self.shot(k, t)
        if k and t < self.starts[k] + XF:
            pic = Image.blend(self.shot(k - 1, t), pic, ease((t - self.starts[k]) / XF))
        fr = Image.new('RGB', (W, H), GROUND); fr.paste(pic, (0, 0), fade_mask())
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        title = min(1, 0.4 + t / 0.3) * ease((TITLE_FOR - t) / 0.5)
        if self.opening is not None:
            if t < self.opening:
                headline(lay, d, self.s, ease((self.opening - t) / 0.3), label=True)
        elif title > 0:
            self.title(fr, lay, d, title)
        ends = self.voice_end + TAIL
        if self.opening is None or t >= self.opening:
            self.label(d, k, t, 1 - ease((t - ends + 0.35) / 0.3))
        for a, b, g in self.cues:
            if a <= t < b:
                self.caption(d, g, min(1, (t - a) / 0.12 + 0.2) * (1 - ease((t - ends + 0.35) / 0.3)))
        fr = Image.alpha_composite(fr.convert('RGBA'), lay).convert('RGB')
        if t > ends:
            fr = self.invitation(fr, ease((t - ends) / 0.4))
        return fr

    def title(self, fr, lay, d, alpha):
        f = font(SERIF, 96, 600); lines = balanced(self.s['title'], f, 900); y = 250
        shade = top_shade().point(lambda v: int(v * alpha))
        fr.paste(Image.new('RGB', shade.size, (8, 7, 6)), (0, 0), shade)
        for line in lines:
            shadowed(d, (LEFT, y), line, f, INK, 255 * alpha); y += 104

    def label(self, d, k, t, alpha):
        while k and not self.s['shots'][k][2] and self.s['shots'][k][1] == self.s['shots'][k - 1][1]:
            k -= 1
        txt = self.s['shots'][k][2]
        a = alpha * ease((t - self.starts[k] - 0.1) / 0.4)
        if not txt or a <= 0:
            return
        f = font(SANS, 25); lines = balanced(txt, f, MEASURE); y = TOP + 262
        for line in lines:
            shadowed(d, (LEFT, y), line, f, MUTED, 235 * a); y += 33

    def caption(self, d, g, alpha):
        f = font(SERIF, 70, 540); words = [self.tok[i][0] for i in g]; i = 0
        measure = MEASURE; n = len(wrap(words, f, measure))
        while measure > MEASURE * 0.6 and len(wrap(words, f, measure - 10)) == n:
            measure -= 10
        for row, line in enumerate(wrap(words, f, measure)):
            x = LEFT; y = TOP + row * 82 + 20
            for w in line:
                shadowed(d, (x, y), w, f, QUOTE if self.tok[g[i]][3] else INK, 255 * alpha)
                x += width(f, w + ' '); i += 1

    def invitation(self, fr, alpha):
        film = scripts.F[self.s['film']][1]
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        f = font(SERIF, 66, 560); lines = balanced(film, f, MEASURE)
        shadowed(d, (LEFT, TOP + 20), 'Watch next · ' + self.s['invite'], font(SANS, 34), MUTED, 255 * alpha)
        y = TOP + 104
        for line in lines:
            shadowed(d, (LEFT, y), line, f, INK, 255 * alpha); y += 74
        mark = logo(); m = mark.copy(); m.putalpha(mark.getchannel('A').point(lambda v: int(v * alpha)))
        lay.alpha_composite(m, (LEFT - 4, y - 38))
        shadowed(d, (LEFT + 70, y + 8), 'Church Family Tree', font(SANS, 32), QUOTE, 255 * alpha)
        return Image.alpha_composite(fr.convert('RGBA'), lay).convert('RGB')


@lru_cache(None)
def headline_lines(title):
    """The size and line breaks, up to three lines, that fill the width most evenly. A `|` in the title sets a break."""
    if '|' in title:
        lines = [q.strip() for q in title.split('|')]
        return max(z for z in range(106, 152, 2) if max(font(SERIF, z, 640).getlength(q) for q in lines) <= 940), lines
    words, found = title.split(), []
    for size in (150, 142, 134, 128, 120, 112, 106):
        f = font(SERIF, size, 640)
        for a in range(1, len(words)):
            for b in [*range(a + 1, len(words)), len(words)]:
                lines = [' '.join(q) for q in (words[:a], words[a:b], words[b:]) if q]
                w = [f.getlength(q) for q in lines]
                if max(w) <= 940:
                    found.append(((max(w) - min(w)) + (150 - size) * 9, size, lines))
    return min(found)[1:]


def headline(lay, d, short, alpha=1, label=False):
    """The title, large, over the foot of the picture, with who, where and when under it, and the mark.

    It ends by 1440: below that YouTube lays its own buttons and the channel name."""
    title = short.get('breaks', short['title']); size, lines = headline_lines(title); f = font(SERIF, size, 640)
    step = int(size * 1.02); y = 1322 - step * (len(lines) - 1); top = y - size - 230
    shade = Image.new('L', (1, H), 0)
    for q in range(max(top, 0), H):
        shade.putpixel((0, q), int(255 * alpha * ease((q - top) / 300)))
    lay.paste(Image.new('RGBA', (W, H), GROUND + (255,)), (0, 0), shade.resize((W, H)))
    for line in lines:
        shadowed(d, (LEFT, y), line, f, INK, 255 * alpha); y += step
    if short.get('who'):
        size = 54
        while font(SANS, size).getlength(short['who']) > 940:
            size -= 1
        shadowed(d, (LEFT, 1436), short['who'], font(SANS, size), QUOTE, 255 * alpha)
    m = logo().copy(); m.putalpha(m.getchannel('A').point(lambda v: int(v * alpha)))
    lay.alpha_composite(m, (LEFT - 4, 1530)); shadowed(d, (LEFT + 72, 1576), 'Church Family Tree', font(SANS, 38), INK, 255 * alpha)
    if label:
        shadowed(d, (LEFT, 1488), short['shots'][0][2], font(SANS, 25), MUTED, 235 * alpha)


@lru_cache(None)
def top_shade():
    m = Image.new('L', (1, 900))
    for y in range(900):
        m.putpixel((0, y), int(215 * (1 - ease((y - 380) / 520))))
    return m.resize((W, 900))


@lru_cache(None)
def logo():
    return Image.open(os.path.join(HERE, 'mark.png')).convert('RGBA')


def render(film, out, audio, fps, scale):
    size = (int(W * scale) // 2 * 2, int(H * scale) // 2 * 2)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{size[0]}x{size[1]}', '-r', str(fps), '-i', '-']
    if audio:
        cmd += ['-i', audio, '-af', 'apad', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000']
    cmd += ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18' if scale == 1 else '27', '-pix_fmt', 'yuv420p',
            '-t', f'{film.end:.3f}', '-movflags', '+faststart', out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(int(film.end * fps) + 1):
        fr = film.frame(k / fps)
        ff.stdin.write((fr if scale == 1 else fr.resize(size, Image.LANCZOS)).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit(f'ffmpeg failed: {out}')
    print(out, f'{film.end:.1f}s')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('slug', nargs='?'); p.add_argument('out', nargs='?')
    p.add_argument('--list', action='store_true'); p.add_argument('--frames'); p.add_argument('--audio')
    p.add_argument('--words'); p.add_argument('--fps', type=int, default=30); p.add_argument('--scale', type=float, default=1)
    a = p.parse_args()
    if a.list:
        for s in scripts.SHORTS:
            print(s['slug'], f"{Film(s['slug']).end:.1f}s", len(s['shots']), 'shots')
        raise SystemExit
    film = Film(a.slug, json.load(open(a.words)) if a.words else None)
    if a.frames:
        os.makedirs(a.frames, exist_ok=True)
        ends = film.starts[1:] + [film.voice_end]
        for k, (x, y) in enumerate(zip(film.starts, ends)):
            film.frame((x + y) / 2 + 0.2).save(os.path.join(a.frames, f'{k + 1:02}.jpg'), quality=88)
        film.frame(film.end - 0.1).save(os.path.join(a.frames, 'end.jpg'), quality=88)
    else:
        render(film, a.out, a.audio, a.fps, a.scale)
