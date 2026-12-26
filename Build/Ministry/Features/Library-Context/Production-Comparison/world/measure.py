import json,sys,collections,statistics as st
sys.path.insert(0,'/home/user/CIC-Project'); X='/tmp/claude-0/s/345617649276/scratchpad/exp/'
from engine.m7.turn_readability import score_turn
D=json.load(open(X+'replies.json')); P=json.load(open(X+'pieces.json'))
for s in 'AB':
    z=[score_turn(t) for k,t in D.items() if k[0]==s]
    if s=='A': print(z[0])
    v=[(x.fk,x.fre) if hasattr(x,'fk') else tuple(vars(x).values())[:2] for x in z]
    print(s,'grade',round(st.mean(a for a,b in v),1),min(v)[0],max(v)[0],'ease',round(st.mean(b for a,b in v)),min(b for a,b in v),'below7',sum(a<7 for a,b in v),'8-10',sum(8<=a<=10 for a,b in v),'>10',sum(a>10 for a,b in v))
use=[json.loads(l) for l in open(X+'B/out/use.jsonl')]
A=[(e['file'],e['line'],k.split('|')[1]) for k,p in P.items() if k[0]=='A' for e in p['evidence']]
W=lambda k:None
n=0; led=collections.Counter(); alone=collections.Counter(); by=[]
for k,p in P.items():
    if k[0]!='B': continue
    for e in p['evidence']:
        n+=1; hits={u['kind'] for u in use for f,l in u['places'] if f==e['file'] and str(l).split('-')[0].isdigit() and abs(int(str(l).split('-')[0])-e['line'])<=15 and u['kind']!='map'}
        inA=any(f==e['file'] and abs(l-e['line'])<=15 for f,l,_ in A)
        fb=e.get('found_by','')
        for h in hits: led[h]+=1; alone[h]+= not inA
        if hits or 'lib.py' in fb or 'meaning' in fb: by.append((k,e['file'][:40],e['line'],sorted(hits),fb,'A too' if inA else 'B only'))
print('B rows',n,'pointed to',led,'B only',alone); [print(b) for b in by]
print(collections.Counter(u['kind'] for u in use)); 
for u in use: print(u['worker'],u['kind'],{a:b for a,b in u['args'].items() if a!='c' and b},len(u['places']))
