"""Builds findings.jsonl, editorial.jsonl and examined-correct.jsonl from scripts/batches/*.py. Run from the repo root.
Fails when an original_claim is not in the census word for word."""
import glob, json, re, runpy
from pathlib import Path
W = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4')
d = json.load(open('cic-website/data/world-census.json'))
M = {m['id']: m for m in d['movements']}; ST = {s['id']: s for s in d['stories']}
def blob(item):
    if item.startswith('map:'): return ST[item[4:]], '10'
    i, _, n = item.partition('#')
    return (M[i]['documentedStories'][int(n)] if n else M[i]), M[i]['era']
rec = {r['key']: r for r in __import__('csv').DictReader(open(W / 'inventory.csv'))}
gaps = open('Build/Ministry/Features/Church-Family-Tree/Open-Gaps.md').read()
F, E, C = [], [], []
for b in sorted(glob.glob(str(W / 'scripts/batches/*.py'))):
    g = runpy.run_path(b)
    F += g.get('F', []); E += g.get('E', []); C += g.get('C', [])
def finish(rows, pre):
    out = []
    for n, r in enumerate(rows, 1):
        obj, era = blob(r['item'])
        flat = [v for v in json.loads(json.dumps(obj)).values()] if isinstance(obj, dict) else []
        text = json.dumps(obj, ensure_ascii=False)
        oc = r['original_claim']
        assert json.dumps(oc, ensure_ascii=False)[1:-1] in text, (r['item'], oc)
        base = dict(id='%s-%03d' % (pre, n), world='church-family-tree', era=int(rec[r['item']]['era']), item=r['item'])
        full = {**base, **{k: '' for k in ('original_claim problem defect_type severity source_file source_lines source_passage supporting_evidence '
            'conflicting_evidence proposed_wording confidence remaining_uncertainty dependencies').split()}, 'known_or_new': 'new',
            'status': 'candidate_prepared', 'candidate_file': '', **{k: v for k, v in r.items() if k != 'item'}}
        rc = rec[r['item']]['recorded']
        if not r.get('needs_new_recording'):
            field_text = obj.get('text') or obj.get('longDescription') or ''
            full['needs_new_recording'] = ('yes' if oc in field_text and rc.startswith('yes') else
                'already stale; waits for a new script' if rc == 'stale' else 'no (not in the recorded text)' if rc.startswith('yes') else 'no (not recorded)')
        if full['source_file'] and not full['source_file'].startswith('http'):
            for f in full['source_file'].split('; '):
                assert Path(f).exists(), f
        out.append(full)
    return out
def dump(name, rows):
    with open(W / name, 'w') as o:
        for r in rows: o.write(json.dumps(r, ensure_ascii=False) + '\n')
f, e = finish(F, 'W4'), finish(E, 'W4E')
dump('findings.jsonl', f); dump('editorial.jsonl', e)
for c in C: blob(c['item'])
dump('examined-correct.jsonl', C)
from collections import Counter
print(len(f), Counter(x['severity'] for x in f), sorted(Counter(x['era'] for x in f).items()), 'editorial', len(e), 'correct', len(C))
