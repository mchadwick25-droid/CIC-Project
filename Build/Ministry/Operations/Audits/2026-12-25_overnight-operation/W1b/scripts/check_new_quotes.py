"""Every quotation of four or more words that a candidate adds must stand in a file the candidate or the baseline cites."""
import re, glob, pathlib, yaml, functools
O=pathlib.Path(__file__).resolve().parents[1]
norm=lambda s: re.sub(r'[^a-z0-9]+',' ',re.sub(r'<note.*?</note>|<[^>]+>','',s,flags=re.S).lower().replace('æ','ae')).strip()
@functools.lru_cache(None)
def text(f): return norm(open(f,encoding='utf-8',errors='replace').read())
def head(p): return open(p,encoding='utf-8').read()[4:].split('\n---',1)[0]
flat=lambda v: ' '.join(map(flat,v.values())) if isinstance(v,dict) else ' '.join(map(flat,v)) if isinstance(v,list) else str(v)
ok=bad=0
for c in sorted(glob.glob(str(O/'candidates/*/*.md'))):
    n=pathlib.Path(c).name; w=pathlib.Path(c).parent.name; b=glob.glob(f'records/{w}/*/{n}')[0]
    new,old=flat(yaml.safe_load(head(c))),flat(yaml.safe_load(head(b)))
    files=set(re.findall(r'cic/texts/[\w.\-]+\.(?:xml|txt)',new))
    for q in re.findall(r'["“]([^"”]{12,}?)["”]',new):
        if len(q.split())<4 or norm(q) in norm(old): continue
        hit=[f for f in files if norm(q) in text(f)]
        ok+=bool(hit); bad+=not hit
        if not hit: print('NOT FOUND',n,'|',q[:140])
print('new quotations found',ok,'not found',bad)
