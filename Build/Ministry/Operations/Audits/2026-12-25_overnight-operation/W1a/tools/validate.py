"""Run engine.m1 gates on each W1a world twice: baseline records, then with candidates laid over them in memory
(loaded from disk, nothing in records/ is written). Prints and saves only findings the overlay adds or removes.
Run from the repo root: python3 <this file>"""
import glob, json, os, sys
from pathlib import Path
import yaml
sys.path.insert(0, os.getcwd())
from engine.m1 import gates, loader, registry
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
fleet = loader.load_fleet_records()
res = {}
for w in sys.argv[1:] or ['alx', 'cappadocian', 'desert', 'syr']:
    files = sorted(glob.glob(os.path.join(OUT, 'candidates', w, '*.md')))
    if not files: continue
    reg = registry.load_registry()
    base = loader.load_world_records(w); over = loader.load_world_records(w)
    ids = set()
    for f in files:
        r = loader.parse_record_file(Path(f).resolve()); ids.add(r['id'])
        r['_path'] = over[r['id']]['_path'] if r['id'] in over else f"records/{w}/{r['record_type']}/{r['id']}.md"
        over[r['id']] = r
    a, b = gates.run_all(base, fleet, reg), gates.run_all(over, fleet, reg)
    out = {}
    for g in b:
        new = [x for x in b[g] if x not in a[g]]; gone = [x for x in a[g] if x not in b[g]]
        if new or gone: out[g] = {'new': new, 'gone': gone}
    st = out.get('status-ready', {}).get('new', [])
    res[w] = {'candidates': len(files), 'baseline_findings': sum(map(len, a.values())), 'overlay_findings': sum(map(len, b.values())), 'diff': out}
    print(w, len(files), 'candidates; baseline', res[w]['baseline_findings'], 'overlay', res[w]['overlay_findings'])
    for g, d in out.items():
        n = d['new'] if 'status draft' not in ' '.join(d['new'][:1]) else [f"{len(d['new'])} expected status-draft findings"]
        for x in n: print('  NEW', g, '|', x[:400])
        for x in d['gone']: print('  GONE', g, '|', x[:200])
for w, r in res.items(): json.dump(r, open(os.path.join(OUT, f'validation-{w}.json'), 'w'), indent=1, ensure_ascii=False)
