"""Looks for every quotation in the people profiles in the Library files that profile names. Letters only, so spacing, line breaks, hyphens and punctuation do not matter. Run from the repo root.
A miss is a lead, not a fault: many quotations are the project's own English from Greek, Latin or Syriac. Works file by file on three processes."""
import json, re, html
from multiprocessing import Pool
from pathlib import Path
OUT = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4e')
TAG, NON, AF = re.compile(r'<[^>]+>'), re.compile(r'[^a-z]'), str.maketrans('áàâäãåéèêëíìîïóòôöõúùûüçñ', 'aaaaaaeeeeiiiiooooouuuucn')
def low(t, xml=False):
    if xml: t = TAG.sub(' ', t)
    if '&' in t: t = html.unescape(t)
    return NON.sub('', t.lower().replace('æ', 'ae').replace('œ', 'oe').translate(AF))
def one(job):
    f, qs = job
    p = Path('cic/texts') / f
    if not p.exists(): return []
    T = low(p.read_text(errors='replace'), f.endswith('.xml'))
    out = []
    for n, parts in qs:
        if all(x in T for x in parts): out.append((n, f, 999)); continue
        w = max(parts, key=len)
        if any(w[k:k + 22] in T for k in range(0, max(1, len(w) - 22), 11)): out.append((n, f, 22))
    return out
if __name__ == '__main__':
    d = json.load(open('cic-website/data/world-census.json'))
    rows, jobs = [], {}
    for m in d['movements']:
        if m.get('kind') != 'person': continue
        fs = sorted(set(re.findall(r'cic/texts/([^"\s;,)]+)', json.dumps([m.get('briefSources'), m.get('card')], ensure_ascii=False))))
        for q in re.findall(r'"([^"]{12,}?)"', re.sub(r'\s+', ' ', m['longDescription'])):
            parts = [x for x in (low(y) for y in re.split(r'…|\.\.\.', q)) if len(x) > 9]
            if not parts: continue
            for f in fs: jobs.setdefault(f, []).append((len(rows), parts))
            rows.append(dict(item=m['id'], quote=q, found='', partly_in=''))
    js = sorted(jobs.items(), key=lambda j: -(Path('cic/texts') / j[0]).stat().st_size if (Path('cic/texts') / j[0]).exists() else 0)
    with Pool(3) as pool:
        for res in pool.imap_unordered(one, js):
            for n, f, k in res:
                if k == 999: rows[n]['found'] = rows[n]['found'] or f
                else: rows[n]['partly_in'] = f
    with open(OUT / 'quote-check.jsonl', 'w') as h:
        for r in rows: h.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(len(js), 'files;', len(rows), 'quotations;', sum(1 for r in rows if r['found']), 'found whole;', sum(1 for r in rows if not r['found'] and r['partly_in']), 'found in part')
