import json,re
from gather import P,Q,lines
strip=lambda s:' '.join(re.sub(r'<[^>]+>',' ',s).split())
def pool(q):
    rows=[(e['file'],e['line'],k[0],e) for k,p in P.items() if k.endswith('|'+q) for e in p['evidence']]
    rows.sort(key=lambda r:(r[0],r[1])); out=[]
    for f,l,s,e in rows:
        if out and out[-1]['f']==f and l-out[-1]['l']<=5: out[-1]['s'].add(s); out[-1]['ws'].append(e['words']); continue
        out.append(dict(f=f,l=l,s={s},e=e,ws=[e['words']]))
    for o in out:
        L=lines(o['f']); x='.xml' in o['f']; a=max(0,o['l']-(2 if x else 4)); t=strip(' '.join(L[a:o['l']+(5 if x else 9)]))
        k=re.sub(r'\W+','',strip(o['ws'][0]))[:18]; o['text']=t[:1000]
    return out
