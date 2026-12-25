"""Draws the fault-rate samples from texts only screened so far (frame.csv, which is status.csv as it stood at commit 607f76f1). Seed 20261225. Run from the repo root.
People: simple random 30. Traditions: eras 4, 7, 8, 9, 10 take 3 each (15), eras 1, 2, 3, 5, 6 share 9. Councils: all 12."""
import csv, json, random
from pathlib import Path
W = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4')
S = [r for r in csv.DictReader(open(W / 'fault-rate/frame.csv'))]
rng = random.Random(20261225)
people = sorted(r['key'] for r in S if r['kind'] == 'person' and r['status'] == 'screened')
P = sorted(rng.sample(people, 30))
trad = {}
for r in S:
    if r['kind'] in ('tradition', 'cross-church movement') and r['status'] in ('screened', 'examined'): trad.setdefault(int(r['era']), []).append(r['key'])
T = []
for e, n in {4: 3, 7: 3, 8: 3, 9: 3, 10: 3, 1: 1, 2: 2, 3: 2, 5: 2, 6: 2}.items(): T += [(e, k) for k in rng.sample(sorted(trad[e]), n)]
C = sorted(r['key'] for r in S if r['kind'] == 'major-council')
json.dump(dict(seed=20261225, people_frame=len(people), tradition_frame={e: len(v) for e, v in sorted(trad.items())}, people=P, traditions=sorted(T), councils=C), open(W / 'fault-rate/sample.json', 'w'), indent=1)
print(P, sorted(T), C, sep='\n')
