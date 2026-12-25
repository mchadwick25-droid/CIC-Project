"""List every guard in a live record (not_for, prefer_instead, cautions, tensions, positions, false_friend, handling) that the draft no longer carries word for word."""
import yaml,pathlib,re
O=pathlib.Path(__file__).resolve().parents[1]; ROOT=pathlib.Path(__file__).resolve().parents[7]
KEYS={'not_for','prefer_instead','cautions','false_friend','tensions','handling','safety','retrieve_when','held_against','concedes'}
def ld(p): return yaml.safe_load(p.read_text(encoding='utf-8')[4:].split('\n---',1)[0])
def items(v,on=False):
    if isinstance(v,dict):
        for k,x in v.items(): yield from items(x,on or k in KEYS)
    elif isinstance(v,list):
        for x in v: yield from items(x,on)
    elif on and v is not None:
        t=str(v)
        yield from (s.strip() for s in re.split(r'(?<=[.;!?])\s+',' '.join(t.split())) if s.strip())
live={p.name:p for p in (ROOT/'records').glob('*/*/*.md')}
n=0
for c in sorted(O.glob('candidates/*/*.md'))+sorted(O.glob('held-for-mark/*/*.md')):
    a,b=list(items(ld(live[c.name]))),' '.join(' '.join(str(x).split()) for x in items(ld(c))); n+=1
    lost=[x for x in a if x not in b]
    if lost: print('##',c.stem); [print('   -',x[:420]) for x in lost]
print(n,'drafts compared')
