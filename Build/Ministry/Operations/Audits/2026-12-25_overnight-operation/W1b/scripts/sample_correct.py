"""Random second look: 15 records per world, drawn from those first judged correct. Seed recorded."""
import json,csv,random,pathlib
O=pathlib.Path(__file__).resolve().parents[1]; SEED=20261225
F={json.loads(l)['record_id'] for l in open(O/'findings.jsonl')}
P={r['record_id']:r['path'] for r in csv.DictReader(open(O/'screening.csv'))}
K=sorted({json.loads(l)['item'] for l in open(O/'examined-correct.jsonl')}-F)
for w in('lpc','don','gallic'):
    pool=[k for k in K if k.startswith(w+'.') and k in P]
    for k in sorted(random.Random(SEED).sample(pool,15)): print(w,len(pool),k,P[k])
