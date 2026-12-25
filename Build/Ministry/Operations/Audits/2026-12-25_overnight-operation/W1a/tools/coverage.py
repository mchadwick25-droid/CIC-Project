"""List claim records whose sources have not been opened, from findings, controls and tools/checks_*.tsv. Run from repo root.
checks_*.tsv columns: record_id, result (correct|faulty|partly), source_file, lines, note"""
import collections, csv, glob, json, os, sys
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {r['record_id']: r for r in csv.DictReader(open(f'{OUT}/screening.csv'))}
F = [json.loads(l) for l in open(f'{OUT}/findings.jsonl')]; C = [json.loads(l) for l in open(f'{OUT}/examined-correct.jsonl')]
st = {}; HELD = {f['record_id'] for f in F if f['status'] == 'unresolved' and f['hold']}
for f in glob.glob(f'{OUT}/tools/checks_*.tsv'):
    for l in open(f):
        if l.strip(): p = l.rstrip('\n').split('\t'); st[p[0]] = p[1]
for c in C:
    i = c['item'].split(' ')[0]
    if i in rows: st.setdefault(i, 'correct')
for f in F:
    if f['record_id'] in rows and f['status'] != 'withdrawn' and f['record_id'] not in HELD: st[f['record_id']] = 'faulty'
if __name__ == '__main__':
    bad = [k for k in st if k not in rows]
    if bad: print('unknown ids', bad)
    for w in ['alx', 'cappadocian', 'desert', 'syr']:
        print(w, collections.Counter(st.get(r, 'open') for r in rows if rows[r]['world'] == w))
        if len(sys.argv) > 1:
            by = collections.defaultdict(list)
            for r in rows:
                if rows[r]['world'] == w and r not in st: by[rows[r]['record_type']].append(r.split('.', 2)[2])
            for t, v in by.items(): print('  ', t, len(v), ' '.join(sorted(v)))
