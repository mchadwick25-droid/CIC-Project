import json,contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from pool import pool,Q
use=[json.loads(l) for l in open('post/out/use.jsonl')]; live=[json.loads(l) for l in open('B/out/use.jsonl')]
near=lambda U,f,l,k=None:sorted({u['kind']+('/'+u['args']['lang'] if u['kind']=='meaning' else '') for u in U if u['kind'] in('meaning','records','links') and (k is None or u['worker']==k) for x,y in u['places'] if x==f and str(y).split('-')[0].isdigit() and abs(int(str(y).split('-')[0])-l)<=15})
t=h=0
for q in Q:
    for o in pool(q):
        t+=1; a=near(use,o['f'],o['l'],q); h+=bool(a)
        if a: print(q,o['f'][:45],o['l'],''.join(sorted(o['s'])),a)
print('pool',t,'shown for the plain question',h)
print('missed passages, shown in the live run / for the plain question:')
for q in('C11.S1','C10.S5','C2.S8','C2.S4','C3.S6','C3.S2','C3.S3','C7.S3','C6.S5','C7.S1','C4.S3'):
    for o in pool(q):
        if len(o['s'])==1: print(q,'only',*o['s'],o['f'][:40],o['l'],'|',o['e']['shows'][:75],'| live',near(live,o['f'],o['l']),'plain',near(use,o['f'],o['l'],q))
