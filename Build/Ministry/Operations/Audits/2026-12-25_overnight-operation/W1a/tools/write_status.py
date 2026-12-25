"""Write progress.json and the counts table from the output files. Run from the repo root."""
import csv, datetime, glob, json, os, sys, collections
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); st = json.load(open(os.path.join(OUT, 'tools/state.json')))
rows = list(csv.DictReader(open(os.path.join(OUT, 'screening.csv')))); F = [x for x in map(json.loads, open(os.path.join(OUT, 'findings.jsonl'))) if x['status'] != 'withdrawn']
sys.path.insert(0, os.path.join(OUT, 'tools')); import coverage as cov
C = [json.loads(l) for l in open(os.path.join(OUT, 'examined-correct.jsonl'))]
tab = []
for w in ['alx', 'cappadocian', 'desert', 'syr']:
    allr = len(glob.glob(f'records/{w}/*/*.md')); cand = len(glob.glob(os.path.join(OUT, 'candidates', w, '*.md')))
    f = [x for x in F if x['world'] == w]; recs = {x['record_id'] for x in f} | {x['item'].split(' ')[0] for x in C if x['world'] == w}
    sev = collections.Counter(x['severity'] for x in f)
    tab.append((w, 'admitted', allr, sum(r['world'] == w for r in rows), st['examined'].get(w, 0), sum(cov.rows[r]['world'] == w and v != 'uncheckable' for r, v in cov.st.items()), len(f), sev['blocking'], sev['major'], sev['minor'], cand))
json.dump({'workstream': 'W1a', 'updated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), 'done': st['done'], 'in_progress': st['in_progress'], 'remaining': st['remaining'], 'blockers': st['blockers'],
  'counts': {'screened': len(rows), 'examined': sum(st['examined'].values()), 'source_verified': sum(t[5] for t in tab), 'candidate_prepared': sum(t[10] for t in tab), 'independently_checked': 0, 'unresolved': sum(x['status'] == 'unresolved' for x in F)},
  'paths': ['screening.csv', 'findings.jsonl', 'examined-correct.jsonl', 'candidates/', 'validation.md', 'validation-<world>.json', 'SUMMARY.md', 'tools/']}, open(os.path.join(OUT, 'progress.json'), 'w'), indent=1, ensure_ascii=False)
print('| World | Construction status | Records total | Screened | Examined | Source-verified | Defects | Blocking | Major | Minor | Candidates |\n|---|---|---|---|---|---|---|---|---|---|---|')
for t in tab: print('| ' + ' | '.join(map(str, t)) + ' |')
