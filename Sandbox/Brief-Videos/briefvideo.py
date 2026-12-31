import json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
XF, LEAD = 0.8, 0.2
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, 'assets')
SERIF = os.path.join(ASSETS, 'EBGaramond[wght].ttf')
SERIFI = os.path.join(ASSETS, 'EBGaramond-Italic[wght].ttf')
SANS = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
SANSM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def ease(x):
    x = max(0, min(1, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, t):
    return a + (b - a) * t


FCH = font(SERIF, 58, 500); FCHS = font(SANSM, 24)
FQ = font(SERIF, 64, 500); FQS = font(SANS, 26); FGR = font(SERIFI, 40, 400)
FMAP = font(SANSM, 30); FMAPB = font(SERIF, 44, 500)
FTITLE = font(SERIF, 132, 500); FNAME = font(SERIF, 76, 500); FNSUB = font(SANS, 28)
FCAP = font(SANS, 31); FTAG = font(SANSM, 21)
FST = font(SANSM, 26); FSUB = font(SANS, 24)

SEA = (14, 24, 30); LAND = (52, 47, 39); COAST = (122, 106, 78)
ACC = (224, 166, 58); INK = (236, 229, 214)
LATER = 'Later imagining · '

# ---------- map ----------
LON0, LON1, LAT0, LAT1 = -12, 48, 24, 56
KX = math.cos(math.radians(40))
MW = 6000
MH = int(MW * (LAT1 - LAT0) / ((LON1 - LON0) * KX))
CITY = {}
RIVERS = False
RIVER = (84, 120, 136)
_BASE = None


def map_region(lon0, lon1, lat0, lat1, width):
    """A sharper base map of a smaller area, with rivers and larger lettering."""
    global LON0, LON1, LAT0, LAT1, MW, MH, RIVERS, _BASE, FMAP, FSUB
    FMAP, FSUB = font(SANSM, 40), font(SANS, 28)
    LON0, LON1, LAT0, LAT1, MW, RIVERS, _BASE = lon0, lon1, lat0, lat1, width, True, None
    MH = int(MW * (LAT1 - LAT0) / ((LON1 - LON0) * KX))


def mxy(lon, lat):
    return ((lon - LON0) / (LON1 - LON0) * MW, (LAT1 - lat) / (LAT1 - LAT0) * MH)


def _land_polygons():
    topo = json.load(open(os.path.join(ASSETS, 'land-50m.json')))
    sc, tr = topo['transform']['scale'], topo['transform']['translate']
    arcs = []
    for arc in topo['arcs']:
        x = y = 0; pts = []
        for dx, dy in arc:
            x += dx; y += dy
            pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)

    def ring(idx):
        out = []
        for i in idx:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(a if not out else a[1:])
        return out
    polys = []
    for g in topo['objects']['land']['geometries']:
        ps = [g['arcs']] if g['type'] == 'Polygon' else g['arcs']
        for p in ps:
            polys.append([ring(r) for r in p])
    return polys


def basemap():
    im = Image.new('RGB', (MW, MH), SEA); d = ImageDraw.Draw(im)
    for p in _land_polygons():
        outer = p[0]
        if not any(LON0 - 5 < x < LON1 + 5 and LAT0 - 5 < y < LAT1 + 5 for x, y in outer[::5]):
            continue
        d.polygon([mxy(x, y) for x, y in outer], fill=LAND)
        for h in p[1:]:
            d.polygon([mxy(x, y) for x, y in h], fill=SEA)
        d.line([mxy(x, y) for x, y in outer], fill=COAST, width=3)
    if RIVERS:
        for line in json.load(open(os.path.join(ASSETS, 'rivers-10m.json'))):
            d.line([mxy(x, y) for x, y in line], fill=RIVER, width=5, joint='curve')
    return im


def map_frame(view, t):
    """view: ((lon, lat), degrees of longitude visible) at start and end."""
    global _BASE
    if _BASE is None:
        _BASE = basemap()
    (c0, z0), (c1, z1) = view; u = ease(t)
    clon = lerp(c0[0], c1[0], u); clat = lerp(c0[1], c1[1], u); zw = lerp(z0, z1, u)
    cx, cy = mxy(clon, clat); cw = zw / (LON1 - LON0) * MW; ch = cw * H / W
    fr = _BASE.resize((W, H), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))

    def to_screen(lon, lat):
        x, y = mxy(lon, lat)
        return ((x - (cx - cw / 2)) / cw * W, (y - (cy - ch / 2)) / ch * H)
    return fr, to_screen


def dot(d, p, r, col):
    x, y = p
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)


def arc_points(a, b, lift, u):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - lift)
    pts = []
    for j in range(101):
        s = j / 100 * u
        pts.append(((1 - s) ** 2 * a[0] + 2 * (1 - s) * s * m[0] + s * s * b[0],
                    (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * m[1] + s * s * b[1]))
    return pts


def dashed(d, pts, width):
    for j in range(0, len(pts) - 1, 4):
        d.line(pts[j:j + 3], fill=ACC + (255,), width=width)


def overlay(fr, lay):
    return Image.alpha_composite(fr.convert('RGBA'), lay).convert('RGB')


# ---------- pictures ----------
PICTURES = ''
KEYS = {}
_CACHE = {}
_FITBG = {}


def img(name):
    path = os.path.join(PICTURES, name)
    if path not in _CACHE:
        _CACHE[path] = Image.open(path).convert('RGB')
    return _CACHE[path]


def cam_crop(src, cx, cy, zw):
    """cx, cy: center (0-1); zw: crop width as a fraction of the picture's width."""
    sw, sh = src.size; cw = zw * sw; ch = cw * H / W
    if ch > sh:
        ch = sh; cw = ch * W / H
    x0 = min(max(cx * sw - cw / 2, 0), sw - cw); y0 = min(max(cy * sh - ch / 2, 0), sh - ch)
    return src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))


def frames_kb(src, keys, t):
    """keys: [time_frac, cx, cy, zw], interpolated."""
    for i in range(len(keys) - 1):
        a, b = keys[i], keys[i + 1]
        if t <= b[0]:
            u = ease((t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 1)
            return cam_crop(src, lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u))
    k = keys[-1]
    return cam_crop(src, k[1], k[2], k[3])


def fit_frame(name, t, z0=1.0, z1=1.08, cy=0.5):
    """The whole picture over a blurred fill of itself, with a slow push-in."""
    src = img(name)
    if name not in _FITBG:
        bg = src.copy(); bg = bg.resize((W, max(H, int(W * bg.height / bg.width)))); top = (bg.height - H) // 2
        bg = bg.crop((0, max(top, 0), W, max(top, 0) + H)).resize((W, H)).filter(ImageFilter.GaussianBlur(40))
        _FITBG[name] = Image.blend(bg, Image.new('RGB', (W, H), (10, 10, 10)), 0.6)
    z = lerp(z0, z1, ease(t)); fr = _FITBG[name].copy()
    h = int(H * 0.92 * z); w = int(src.width * h / src.height)
    if w > W * 0.96 * z:
        w = int(W * 0.96 * z); h = int(src.height * w / src.width)
    if h > src.height * 2.4 * z:
        h = int(src.height * 2.4 * z); w = int(src.width * h / src.height)
    fg = src.resize((w, h), Image.LANCZOS); fr.paste(fg, ((W - w) // 2, int((H - h) * cy)))
    return fr


# ---------- text ----------
def text_layer(fr, lines, alpha):
    if alpha <= 0:
        return fr
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y, txt, f, col, anchor) in lines:
        a = int(col[3] * alpha) if len(col) > 3 else int(255 * alpha)
        d.text((x + 2, y + 2), txt, font=f, fill=(0, 0, 0, int(a * 0.55)), anchor=anchor)
        d.text((x, y), txt, font=f, fill=col[:3] + (a,), anchor=anchor)
    return overlay(fr, lay)


def wrap(txt, f, maxw):
    out = []; cur = ''
    for w in txt.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) > maxw and cur:
            out.append(cur); cur = w
        else:
            cur = t
    return out + [cur]


_SHADE = None


def caption(fr, txt, tl, dur):
    """A readable caption line on a soft dark band; a caption starting
    'Later imagining · ' gets its own tag above the line."""
    global _SHADE
    a = min(ease((tl - 1.0) / 0.8), ease((dur - tl - 0.6) / 0.8))
    if a <= 0:
        return fr
    if _SHADE is None:
        m = Image.new('L', (1, 240))
        for y in range(240):
            m.putpixel((0, y), int(205 * (y / 239) ** 1.3))
        _SHADE = m.resize((W, 240))
    fr = fr.copy(); fr.paste(Image.new('RGB', (W, 240), (0, 0, 0)), (0, H - 240), _SHADE.point(lambda v: int(v * a)))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if txt.startswith(LATER):
        txt = txt[len(LATER):]
        lab = 'LATER IMAGINING'; tw = FTAG.getlength(lab) + 30
        d.rounded_rectangle((70, H - 132, 70 + tw, H - 96), radius=8, fill=(20, 16, 10, int(200 * a)),
                            outline=(230, 175, 90, int(255 * a)), width=2)
        d.text((70 + 15, H - 114), lab, font=FTAG, fill=(236, 184, 100, int(255 * a)), anchor='lm')
    d.text((72, H - 58), txt, font=FCAP, fill=(0, 0, 0, int(140 * a)), anchor='ls')
    d.text((70, H - 60), txt, font=FCAP, fill=(244, 240, 232, int(240 * a)), anchor='ls')
    return overlay(fr, lay)


# ---------- shots: each returns fn(tl, dur) -> frame ----------
SERIES = ''


def IMG(name, cap, key=None, fit=None):
    """key: a framing in the episode's framings.json; fit: (z0, z1, cy)."""
    def fn(tl, dur):
        if key:
            fr = frames_kb(img(name), KEYS[key], tl / dur)
        else:
            z0, z1, cy = fit or (1.0, 1.08, 0.5)
            fr = fit_frame(name, tl / dur, z0, z1, cy)
        return caption(fr, cap, tl, dur)
    return fn


def TITLE(fn, title, part):
    def g(tl, dur):
        fr = fn(tl, dur); a = min(ease((tl - 0.6) / 1.0), ease((min(dur, 9) - tl - 0.6) / 0.8))
        return text_layer(fr, [(W - 80, H - 150, title, FCH, (240, 234, 222), 'rs'),
                               (W - 80, H - 104, f'{SERIES} · Part {part}', FCHS, (214, 205, 190), 'rs')], a)
    return g


def OPENING(fn, title, sub):
    """The episode's title, large, over its first picture."""
    def g(tl, dur):
        fr = fn(tl, dur); a = min(ease((tl - 0.2) / 0.8), ease((dur - tl - 0.1) / 0.6))
        fr = Image.blend(fr, Image.new('RGB', (W, H), (8, 10, 12)), 0.5 * a)
        return text_layer(fr, [(W / 2, H / 2 - 30, title, FTITLE, (246, 240, 226), 'mm'),
                               (W / 2, H / 2 + 78, sub, FMAPB, (236, 228, 212), 'mm')], a)
    return g


def NAME(items, sub=None, bg=(24, 22, 20)):
    """items: (text, seconds into the shot when it appears)."""
    def fn(tl, dur):
        fr = Image.new('RGB', (W, H), bg); n = len(items); lines = []
        y0 = H / 2 - (n - 1) * 55 - (30 if sub else 0)
        for i, (txt, at) in enumerate(items):
            a = min(ease((tl - at) / 0.8), ease((dur - tl - 0.3) / 0.8))
            if a > 0:
                lines.append((W / 2, y0 + i * 110, txt, FNAME, (242, 236, 222, int(255 * a)), 'mm'))
        fr = text_layer(fr, lines, 1.0)
        if sub:
            fr = text_layer(fr, [(W / 2, y0 + (n - 1) * 110 + 90, sub, FNSUB, (200, 194, 180), 'mm')],
                            min(ease((tl - 0.8) / 0.8), ease((dur - tl - 0.3) / 0.8)))
        return fr
    return fn


def QUOTECARD(text, src, greek=None, bg=(20, 30, 25), width=1100):
    def fn(tl, dur):
        fr = Image.new('RGB', (W, H), bg); ls = wrap('“' + text + '”', FQ, width); y0 = H / 2 - len(ls) * 42 - 30
        a = min(ease((tl - 0.3) / 1.2), ease((dur - tl - 0.3) / 0.8))
        lines = [(W / 2, y0 + i * 84, l, FQ, (242, 238, 228), 'mm') for i, l in enumerate(ls)]
        lines.append((W / 2, y0 + len(ls) * 84 + 30, src, FQS, (200, 196, 184), 'mm'))
        if greek:
            fr = text_layer(fr, [(W / 2, H - 150, greek, FGR, (242, 238, 228, 70), 'mm')],
                            min(ease((tl - 2.0) / 1.5), ease((dur - tl - 0.3) / 0.8)))
        return text_layer(fr, lines, a)
    return fn


def PIN(name, view):
    """One city, pulsing, with a large label."""
    def fn(tl, dur):
        fr, S = map_frame(view, tl / dur)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); p = S(*CITY[name])
        pulse = (math.sin(tl * 3) + 1) / 2
        dot(d, p, 14 + 10 * pulse, ACC + (int(60 * (1 - pulse)),)); dot(d, p, 10, ACC + (255,))
        fr = overlay(fr, lay)
        return text_layer(fr, [(p[0] + 28, p[1] + 12, name, FMAPB, INK, 'ls')], ease((tl - 0.5) / 0.8))
    return fn


def SCATTER(names, view, first=1.5, step=1.7):
    """Cities appear one after another as the map pulls back; the first is there from the start."""
    def fn(tl, dur):
        fr, S = map_frame(view, min(tl / 5.0, 1))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); lines = []
        for i, n in enumerate(names):
            a = ease((tl - (first + i * step if i else 0)) / 0.7)
            if a <= 0:
                continue
            p = S(*CITY[n]); dot(d, p, 9, ACC + (int(255 * a),))
            lines.append((p[0] + 16, p[1] - 12, n, FMAP, INK + (int(235 * a),), 'ls'))
        return text_layer(overlay(fr, lay), lines, 1.0)
    return fn


def PLACES(names, view, label_at=None, region=None, below=(), notes=(), now=None, line=None):
    """Pulsing cities; region: (label, (lon, lat), radius) drawn as a soft oval;
    notes: (text, (lon, lat)) lettered on the map, such as a river's name;
    now: today's name of a place, under its label; line: (from, to, seconds) a dashed journey."""
    label_at = label_at or {}

    def fn(tl, dur):
        fr, S = map_frame(view, min(tl / 4.0, 1))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); lines = []
        if region:
            p = S(*region[1]); a = ease((tl - 0.5) / 1.0); r = region[2]
            d.ellipse((p[0] - r, p[1] - r * 0.6, p[0] + r, p[1] + r * 0.6), fill=ACC + (int(50 * a),),
                      outline=ACC + (int(160 * a),), width=3)
            lines.append((p[0], p[1], region[0], FMAPB, INK + (int(240 * a),), 'mm'))
        for txt, at in notes:
            lines.append((*S(*at), txt, FGR, (170, 196, 206, int(230 * ease((tl - 0.6) / 1.0))), 'mm'))
        if line:
            dashed(d, arc_points(S(*CITY[line[0]]), S(*CITY[line[1]]), 110, ease((tl - line[2]) / 2.5)), 5)
        for n in names:
            at = label_at.get(n, 0.4); a = ease((tl - at) / 0.7)
            if a <= 0:
                continue
            p = S(*CITY[n]); pulse = (math.sin((tl - at) * 3) + 1) / 2
            dot(d, p, 12 + 8 * pulse, ACC + (int(60 * (1 - pulse) * a),)); dot(d, p, 9, ACC + (int(255 * a),))
            sub = (now or {}).get(n)
            off = (18, 44 if now else 30) if n in below else (18, -44 if sub else -12)
            lines.append((p[0] + off[0], p[1] + off[1], n, FMAP, INK + (int(235 * a),), 'ls'))
            if sub:
                lines.append((p[0] + off[0], p[1] + off[1] + 34, sub, FSUB, (196, 188, 170, int(225 * a)), 'ls'))
        return text_layer(overlay(fr, lay), lines, 1.0)
    return fn


def ARC(a_name, b_name, view):
    """One letter carried from one city to another."""
    def fn(tl, dur):
        fr, S = map_frame(view, min(tl / 2.5, 1))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        a, b = S(*CITY[a_name]), S(*CITY[b_name])
        dashed(d, arc_points(a, b, 140, ease((tl - 0.8) / 3.0)), 5)
        ab = ease((tl - 3.6) / 0.5)
        dot(d, a, 10, ACC + (255,)); dot(d, b, 10, ACC + (int(255 * ab),))
        return text_layer(overlay(fr, lay), [(a[0] + 18, a[1] + 40, a_name, FMAP, INK, 'ls'),
                                             (b[0] + 18, b[1] + 36, b_name, FMAP, INK + (int(235 * ab),), 'ls')], 1.0)
    return fn


def ROUTE(stops, view, start=0.8, leg=2.6):
    """A journey through several cities, one leg after another."""
    def fn(tl, dur):
        fr, S = map_frame(view, min(tl / 2.5, 1))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); lines = []
        for k in range(len(stops) - 1):
            u = ease((tl - start - k * leg) / leg)
            if u > 0:
                dashed(d, arc_points(S(*CITY[stops[k]]), S(*CITY[stops[k + 1]]), 120, u), 5)
        for k, n in enumerate(stops):
            a = 1.0 if k == 0 else ease((tl - start - k * leg + 0.2) / 0.5)
            if a <= 0:
                continue
            p = S(*CITY[n]); dot(d, p, 10, ACC + (int(255 * a),))
            lines.append((p[0] + 18, p[1] + 36, n, FMAP, INK + (int(235 * a),), 'ls'))
        return text_layer(overlay(fr, lay), lines, 1.0)
    return fn


def LETTERS(routes, view):
    """Several letters at once, each drawn from sender to receiver, one second apart."""
    def fn(tl, dur):
        fr, S = map_frame(view, min(tl / 2.0, 1))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); lines = []; shown = {}
        for k, (a0, b0) in enumerate(routes):
            st = 0.6 + k * 1.0; u = ease((tl - st) / 1.8)
            if u <= 0:
                continue
            dashed(d, arc_points(S(*CITY[a0]), S(*CITY[b0]), 90, u), 4)
            shown[a0] = 1.0; shown[b0] = max(shown.get(b0, 0), ease((tl - st - 1.6) / 0.5))
        for n, al in shown.items():
            if al <= 0:
                continue
            p = S(*CITY[n]); dot(d, p, 9, ACC + (int(255 * al),))
            lines.append((p[0] + 16, p[1] - 12, n, FMAP, INK + (int(235 * al),), 'ls'))
        return text_layer(overlay(fr, lay), lines, 1.0)
    return fn


def STRANDS(*strands):
    """Separate lines of nodes, one under another: (title, [(label, sub, appear_at)])."""
    ys = {2: (H / 2 - 170, H / 2 + 150)}[len(strands)]

    def fn(tl, dur):
        fr = Image.new('RGB', (W, H), (24, 22, 20)); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay); lines = []
        for (title, nodes), y in zip(strands, ys):
            a0 = min(ease((tl - nodes[0][2] + 0.2) / 0.7), ease((dur - tl - 0.3) / 0.8))
            if a0 > 0:
                lines.append((180, y - 95, title, FST, (214, 205, 190, int(255 * a0)), 'ls'))
            n = len(nodes)
            xs = [180 + i * (W - 360) / max(n - 1, 1) for i in range(n)] if n > 3 else [180 + i * 520 for i in range(n)]
            for i, (lab, sub, at) in enumerate(nodes):
                a = min(ease((tl - at) / 0.7), ease((dur - tl - 0.3) / 0.8))
                if a <= 0:
                    continue
                if i > 0:
                    d.line([(xs[i - 1] + 22, y), (xs[i] - 22, y)], fill=ACC + (int(200 * a),), width=3)
                dot(d, (xs[i], y), 10, ACC + (int(255 * a),))
                lines.append((xs[i], y - 30, lab, FMAP, INK + (int(240 * a),), 'ms'))
                if sub:
                    lines.append((xs[i], y + 46, sub, FSUB, (190, 184, 170, int(220 * a)), 'ms'))
        return text_layer(overlay(fr, lay), lines, 1.0)
    return fn


END_NOTE = 'Picture credits and full captions are in the description'


def END(tl, dur):
    fr = Image.new('RGB', (W, H), (14, 14, 14)); a = ease((tl - 0.3) / 1.0)
    return text_layer(fr, [(W / 2, H / 2 - 40, SERIES, FCH, (240, 234, 222), 'mm'),
                           (W / 2, H / 2 + 40, END_NOTE,
                            FCHS, (200, 194, 180), 'mm')], a)


# ---------- timeline ----------
CUES = []


def timeline(shots, end):
    """shots: [(start_seconds, fn)]; each runs until the next starts."""
    CUES.clear()
    for i, (t, fn) in enumerate(shots):
        CUES.append((t, shots[i + 1][0] if i + 1 < len(shots) else end, fn))


def frame_at(t):
    for i, (a, b, fn) in enumerate(CUES):
        if a <= t < b:
            fr = fn(t - a, b - a)
            if i + 1 < len(CUES) and t > b - LEAD:
                a2, b2, fn2 = CUES[i + 1]
                fr = Image.blend(fr, fn2(max(t - a2, 0), b2 - a2), ease((t - (b - LEAD)) / XF))
            if i > 0 and t < a + XF - LEAD:
                a0, b0, fn0 = CUES[i - 1]
                fr = Image.blend(fn0(t - a0, b0 - a0), fr, ease((t - (a - LEAD)) / XF))
            return fr
    return Image.new('RGB', (W, H))


def load_episode(folder):
    """Runs the episode's shots.py; returns its namespace (AUDIO, DURATION, ...)."""
    global PICTURES, KEYS, SERIES, END_NOTE
    folder = os.path.abspath(folder)
    PICTURES = os.path.join(folder, 'pictures')
    KEYS = json.load(open(os.path.join(folder, 'framings.json')))
    ns = {'__name__': 'episode'}
    exec(open(os.path.join(folder, 'shots.py')).read(), ns)
    SERIES = ns['SERIES']
    END_NOTE = ns.get('END_NOTE', END_NOTE)
    return ns
