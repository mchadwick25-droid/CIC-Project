"""Run the engine's own gate battery on the baseline records and on the records with the W1b candidates in memory."""
import sys, glob, os, pathlib, collections, copy
for k in ('ANTHROPIC_API_KEY','AWS_ACCESS_KEY_ID','AWS_SECRET_ACCESS_KEY','ELEVENLABS_API_KEY'): os.environ.pop(k, None)
sys.path.insert(0, '.')
from engine.m1 import gates, loader
from engine.m1.registry import load_registry
HERE = pathlib.Path(__file__).resolve().parents[1]
fleet = loader.load_fleet_records()
try: registry = load_registry()
except TypeError: registry = load_registry(pathlib.Path('records/worlds'))
tot = 0
for w in sys.argv[1:] or ('lpc','don','gallic'):
    base = loader.load_world_records(w)
    cand = copy.deepcopy(base)
    n = 0
    for f in sorted((HERE/'candidates'/w).glob('*.md')):
        r = loader.parse_record_text(f.read_text(encoding='utf-8'), str(f))
        old = base[r['id']]; r['_path'] = old['_path']
        for k in old:
            if k.startswith('_') and k not in r: r[k] = old[k]
        cand[r['id']] = r; n += 1
    A, B = gates.run_all(base, fleet, registry), gates.run_all(cand, fleet, registry)
    print(f'\n== {w}: {n} candidates; findings baseline {sum(map(len,A.values()))}, candidate {sum(map(len,B.values()))}')
    for g in A:
        a, b = collections.Counter(A[g]), collections.Counter(B[g])
        new, gone = list((b-a).elements()), list((a-b).elements())
        if new or gone: print(f'  [{g}] new {len(new)}, cleared {len(gone)}')
        for x in new: print('     +', x[:330])
