"""Search the Library texts mapped to the constructed worlds two ways and compare.

literal : the pattern against the raw file, as coverage_search.py does.
tolerant: tags removed, words split by a hyphen at a line end rejoined, soft hyphens dropped,
          long s read as s, and every run of white space read as one space.

Read-only, standard library and PyYAML, no network. Run from the repository root:
    python3 tolerant_search.py OUT.json [world,world]
Only files whose map row has role 'tradition' are searched, and only files in English.
For a shared XML volume the search keeps to the divisions the map row names, if it names them.
A hit is a lead. It is not evidence until someone reads it.
"""
import bisect, json, os, re, sys, time
from multiprocessing import Pool
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
T = {}
exec(open(HERE + '/terms.py').read())
MAP = {'alx': 'alexandria-catechetical', 'cappadocian': 'cappadocian-nicene-pastoral-monastic-tradition', 'desert': 'desert-monasticism', 'don': 'donatism', 'gallic': 'gallic-monastic-ascetic-christianity', 'hal': 'hieronymian-ascetic-literary', 'ijc': 'imperial-juridical-christianity', 'lpc': 'latin-pastoral-congregational-christianity', 'pahc': 'post-apostolic-house-church', 'rzg': 'the-reformed-cities-zurich-and-geneva', 'syr': 'syriac-edessa-nisibis', 'witt': 'lutheran-wittenberg-and-its-congregations'}
CAP = 40

def scope(L, rows):
    if any('whole' in str(r['locus']).lower() for r in rows): return [(0, len(L))], 'whole file'
    ids = {m.group(1) for r in rows for i in (r.get('locus_ids') or []) for m in [re.match(r'div\d:([\w.]+)$', str(i))] if m}
    if ids:
        d = [(n, int(m.group(1)), (re.search(r'\bid="([^"]+)"', l) or [0, ''])[1]) for n, l in enumerate(L) for m in [re.search(r'<div(\d)\b', l)] if m]
        out = [(n, next((n2 for n2, l2, _ in d[i + 1:] if l2 <= lv), len(L))) for i, (n, lv, x) in enumerate(d) if x in ids]
        if out: return out, 'named divisions'
    return [(0, len(L))], 'whole file, place not resolved'

def tolerant(L, spans):
    buf, starts, nums, p, join = [], [], [], 0, False
    for a, b in spans:
        for n in range(a, b):
            c = ' '.join(re.sub(r'<[^>]+>', '', L[n]).replace('\u00ad', '').replace('ſ', 's').split()).lower()
            if not c: continue
            if not join and buf: buf.append(' '); p += 1
            join = len(c) > 2 and c[-1] in '-¬' and c[-2].isalpha()
            if join: c = c[:-1]
            starts.append(p); nums.append(n + 1); buf.append(c); p += len(c)
    return ''.join(buf), starts, nums

def job(a):
    w, f, rows = a
    raw = open('cic/texts/' + f, errors='replace').read()
    mid = raw[len(raw) // 3:len(raw) // 3 + 200000].lower().split()
    if mid.count('the') / max(1, len(mid)) <= .025: return w, f, None, {}
    L = raw.split('\n'); sp, how = scope(L, rows)
    lit = '\n'.join('\n'.join(L[x:y]) for x, y in sp).lower()
    tol, st, nu = tolerant(L, sp); res = {}
    for q, pat in T.items():
        x = re.compile(pat); k = 0; first = []
        for m in x.finditer(tol):
            k += 1
            if len(first) < 6: first.append(nu[bisect.bisect_right(st, m.start()) - 1])
            if k >= CAP: break
        if not k: continue
        j = 0
        for m in x.finditer(lit):
            j += 1
            if j >= CAP: break
        res[q] = (j, k, first)
    return w, f, how, res

if __name__ == '__main__':
    want = sys.argv[2].split(',') if len(sys.argv) > 2 else list(MAP)
    J = []
    for w in want:
        fs = {}
        for r in yaml.load(open(f'cic/corpus-map/{MAP[w]}.yaml'), Loader=yaml.CSafeLoader)['works']:
            if r['role'] == 'tradition': fs.setdefault(r['source_file'], []).append(r)
        J += [(w, f, r) for f, r in fs.items()]
    J.sort(key=lambda a: -os.path.getsize('cic/texts/' + a[1]))
    t = time.time(); out = {w: {'not_english': [], 'files': {}} for w in want}
    with Pool(max(1, os.cpu_count() - 1)) as P:
        for w, f, how, res in P.imap_unordered(job, J):
            if how is None: out[w]['not_english'].append(f)
            else: out[w]['files'][f] = {'scope': how, 'hits': res}
    json.dump(out, open(sys.argv[1], 'w'))
    print(round(time.time() - t), 's', {w: (len(o['files']), len(o['not_english'])) for w, o in out.items()})
