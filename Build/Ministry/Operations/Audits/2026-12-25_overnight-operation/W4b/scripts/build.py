"""Build W4b outputs from the batch files. Run from the repo root. Checks each quoted claim and passage."""
import collections, csv, glob, json, re, runpy, sys, unicodedata
from pathlib import Path
OUT = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4b')
sys.path.insert(0, str(OUT / 'scripts'))
import common
for b in sorted(glob.glob(str(OUT / 'scripts/batches/*.py'))): runpy.run_path(b)
d = json.load(open('cic-website/data/world-census.json'))
W4 = OUT.parent / 'W4'
st = {r['key']: r for r in csv.DictReader(open(W4 / 'status.csv'))}
inv = {r['key']: r for r in csv.DictReader(open(W4 / 'inventory.csv'))}
S = {}
for m in d['movements']:
    if m['era'] > 5: continue
    for i, s in enumerate(m.get('documentedStories') or []):
        S['%s#%d' % (m['id'], i)] = (m['era'], s)
def norm(t):
    t = re.sub(r'<note\b.*?</note>', ' ', t, flags=re.S); t = re.sub(r'</?[A-Za-z][^<>]*>', ' ', t)
    t = unicodedata.normalize('NFD', t.lower()); t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[\W\d_]+', '', t.replace('-\n', ''))
def key(f): return (f.get('late', 0), ORD[f['item']])
ORD = {k: n for n, k in enumerate(S)}
common.FIND.sort(key=key)
for n, f in enumerate(common.FIND, 1): f.update(common.AMEND.pop('W4b-%03d' % n, {}))
assert not common.AMEND, list(common.AMEND)
bad = 0
def src(f, lines):
    out = ''; L = open(f, errors='replace', newline='\n').read().split('\n')
    for a, b in re.findall(r'(\d+)(?:-(\d+))?', lines): out += '\n'.join(L[int(a) - 6 if int(a) > 6 else 0:int(b or a) + 5]) + '\n'
    return out
for f in common.FIND:
    if f['original_claim'] not in S[f['item']][1]['text'] and f['original_claim'] != S[f['item']][1]['title']:
        print('CLAIM NOT IN TEXT', f['item'], f['original_claim'][:70]); bad += 1
    if f['source_lines']:
        t = norm(src(f['source_file'], f['source_lines']))
        for part in re.split(r'…|\.\.\.|\[[^\]]*\]', f['source_passage']):
            if norm(part) and norm(part) not in t: print('PASSAGE NOT FOUND', f['item'], part[:70]); bad += 1
order = {k: n for n, k in enumerate(S)}
common.FIND.sort(key=lambda f: (f.pop('late', 0), order[f['item']]))
sevs = collections.Counter(f['severity'] for f in common.FIND)
with open(OUT / 'findings.jsonl', 'w') as o:
    for n, f in enumerate(common.FIND, 1):
        r = dict(id='W4b-%03d' % n, world='church-family-tree', era=S[f['item']][0]); r.update(f)
        f['id'] = r['id']
        r.update(dependencies='', status='candidate_prepared', candidate_file='corrections/Corrections.md',
                 needs_new_recording='yes' if inv[f['item']]['recorded'] == 'yes' and f['original_claim'] != S[f['item']][1]['title'] else 'no')
        o.write(json.dumps(r, ensure_ascii=False) + '\n')
with open(OUT / 'examined-correct.jsonl', 'w') as o:
    for r in sorted(common.OK, key=lambda r: order[r['item']]): o.write(json.dumps(r, ensure_ascii=False) + '\n')
faulty = {f['item'] for f in common.FIND}; serious = {f['item'] for f in common.FIND if f['severity'] != 'minor'}
rows = []
for k, (era, s) in S.items():
    m = common.MATCH.get(k, {}); w = st[k]
    skip = w['status'] == 'candidate_prepared' or w['status'] == 'source_verified'
    v = m.get('verdict', '')
    if not v and k in faulty: v = 'faulty'
    if not v and k in {r['item'] for r in common.OK}: v = 'correct'
    rows.append(dict(key=k, era=era, title=s['title'], tree_label=s['verification'], w4_status=w['status'], match=m.get('match', 'held' if v else ''),
        primary_file=m.get('file') or next((r['source_file'] for r in common.OK + common.FIND if r['item'] == k), ''), work=m.get('work', ''), verdict=v, worst=('' if v == 'w4' else 'serious' if k in serious else 'minor' if k in faulty else ''), note=m.get('note', '')))
with open(OUT / 'primary-text-match.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
c = ['# Proposed corrections, eras 1 to 5 documented stories (W4b)', '',
     'Proposed for Mark’s review. Nothing here is approved and no live text was changed. Each entry gives the words now on the page, the replacement, and the lines of the source.', '']
last = 0
for f in common.FIND:
    era, s = S[f['item']]
    if era != last: c += ['## Era %d' % era, '']; last = era
    c += ['### %s, %s: %s' % (f['id'], f['severity'], s['title']), '', '`%s`. %s' % (f['item'], f['problem']), '',
          '- **Now:** ' + f['original_claim'], '- **Proposed:** ' + (f['proposed_wording'] or '(cut)'),
          '- **Source:** `%s`, lines %s. “%s”' % (f['source_file'], f['source_lines'], f['source_passage'])]
    if f.get('apply'): c.append('- **Before use:** ' + f['apply'])
    g = ['%s reviewer: %s' % (w, f[k]['severity'] if f[k]['severity'] != 'as W4b' else 'same grade') for k, w in (('review1', 'first'), ('review3', 'third')) if f.get(k)]
    if g: c.append('- **Reviewed:** ' + '; '.join(g))
    if f['conflicting_evidence'].startswith('The ') and 'reviewer' in f['conflicting_evidence']: c.append('- **Views differ:** ' + f['conflicting_evidence'])
    if f['remaining_uncertainty']: c.append('- **Limit:** ' + f['remaining_uncertainty'])
    c.append('')
(OUT / 'corrections/Corrections.md').write_text('\n'.join(c))
print('findings', len(common.FIND), dict(sevs), '| correct', len(common.OK), '| bad', bad)
for e in range(1, 6):
    R = [r for r in rows if r['era'] == e]; g = lambda k, v: sum(r[k] == v for r in R)
    print(e, 'stories', len(R), 'held', g('match', 'held'), 'not_held', g('match', 'not_held'), 'uncertain', g('match', 'uncertain'), 'open', g('match', ''),
          '| correct', g('verdict', 'correct'), 'faulty', g('verdict', 'faulty'), 'serious', g('worst', 'serious'), 'partial', g('verdict', 'partial'))
