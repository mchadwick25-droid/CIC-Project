"""For every quoted phrase of 5+ words in a census text, find the Library files that hold it (5-word shingles).
Output: quote-match.jsonl, one line a quote: key, quote, best files with share of shingles found and a line number."""
import json, re, sys, unicodedata
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path
N = 5
W = re.compile(r"[^\W_]+")
def words(t):
    t = unicodedata.normalize('NFKD', t).lower().replace('’', '').replace("'", '').replace('‘', '')
    return W.findall(''.join(c for c in t if not unicodedata.combining(c)))
def quotes(t):
    out = []
    for p in (r'“([^”]{15,900})”', r'"([^"]{15,900})"', r"(?<![\w’])‘(.{15,900}?)’(?![\w])", r"(?<!\w)'(.{15,900}?)'(?!\w)"):
        out += re.findall(p, t, re.S)
    return [q for q in out if len(W.findall(q)) >= N]
d = json.load(open('cic-website/data/world-census.json'))
Q = []
for m in d['movements']:
    if m.get('longDescription'): Q += [(m['id'], q) for q in quotes(m['longDescription'])]
    if m.get('legacy'): Q += [(m['id'] + '.legacy', q) for q in quotes(m['legacy'])]
    for i, s in enumerate(m.get('documentedStories') or []):
        if 'Easter quarrel' in s['title']: continue
        Q += [('%s#%d' % (m['id'], i), q) for q in quotes(s['text'])]
for s in d['stories']: Q += [('map:' + s['id'], q) for q in quotes(s['text'])]
SH = defaultdict(list)
LEN = []
for n, (k, q) in enumerate(Q):
    w = words(q); g = {' '.join(w[i:i + N]) for i in range(len(w) - N + 1)}
    LEN.append(max(len(g), 1))
    for s in g: SH[s].append(n)
FIRST = {s.split(' ', 1)[0] for s in SH}
def scan(f):
    hits = defaultdict(dict)
    try: raw = open(f, encoding='utf-8', errors='replace').read()
    except OSError: return f, {}
    raw = re.sub(r'(\w)[-¬]\n\s*(\w)', r'\1\2', raw)
    raw = re.sub(r'<[^>\n]{1,300}>', ' ', raw)
    ws, ln = [], []
    for i, line in enumerate(raw.split('\n'), 1):
        x = words(line); ws += x; ln += [i] * len(x)
    for i in range(len(ws) - N + 1):
        if ws[i] in FIRST:
            s = ' '.join(ws[i:i + N])
            for n in SH.get(s, ()): hits[n].setdefault(s, ln[i])
    return f, {n: (len(h) / LEN[n], min(h.values())) for n, h in hits.items()}
if __name__ == '__main__':
    files = [str(p) for p in Path('cic/texts').rglob('*') if p.is_file() and p.suffix in ('.txt', '.xml', '.htm', '.html', '.md', '.json', '.csv')]
    best = defaultdict(list)
    with Pool() as p:
        for f, h in p.imap_unordered(scan, files, chunksize=4):
            for n, (sh, l) in h.items(): best[n].append((round(sh, 2), f, l))
    with open(sys.argv[1], 'w') as o:
        for n, (k, q) in enumerate(Q):
            b = sorted(best.get(n, []), reverse=True)[:4]
            o.write(json.dumps(dict(key=k, quote=q, coverage=b[0][0] if b else 0, files=b), ensure_ascii=False) + '\n')
    print(len(files), len(Q))
