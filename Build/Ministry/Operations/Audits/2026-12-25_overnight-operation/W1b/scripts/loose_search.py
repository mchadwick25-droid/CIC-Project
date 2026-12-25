"""Whitespace-, hyphen- and line-break-insensitive search: loose_search.py <file> [from-to] <pattern> ..."""
import re,sys
f=sys.argv[1]; a=sys.argv[2:]; L=open(f,encoding='utf-8',errors='replace').read().split('\n')
b=0
if re.fullmatch(r'\d+-\d+',a[0]): x,y=map(int,a.pop(0).split('-')); b=x-1; L=L[x-1:y]
t='';pos=[]
for i,l in enumerate(L):
    l=re.sub(r'<[^>]*>',' ',l).lower().rstrip()
    j=l.endswith('-'); l=l[:-1] if j else l+' '
    t+=l; pos+= [i]*len(l)
for p in a:
    q=re.compile(r'\s+'.join(p.lower().split()))
    m=[b+pos[k.start()]+1 for k in q.finditer(t)]
    print(f"{p!r}: {len(m)} {m[:12]}")
