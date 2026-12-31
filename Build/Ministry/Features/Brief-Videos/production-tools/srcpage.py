# srcpage.py <ref.md> <slug> <Title>: film reference document -> sources page text, American spelling, clean blocks
import re,sys; sys.path.insert(0,'tools')
from check_spelling import fix_text
f,slug,title=sys.argv[1:4]; t=open(f).read()
a=f'# {title}: reference document'; assert t.count(a)==1; t=t.replace(a,f'# {title}: sources and pictures')
assert 'This document goes with the film.' in t; t=t.replace('This document goes with the film.',f'This page goes with the film *{title}*, by Faithways Studio.')
t=fix_text(t)
L=t.split('\n');o=[]
for i,l in enumerate(L):
    if l.startswith('- ') and o and o[-1] and not o[-1].startswith('- '): o.append('')
    if re.match(r'#{2,3} ',l) and o and o[-1]: o.append('')
    o.append(l)
    if re.match(r'#{2,3} ',l) and i+1<len(L) and L[i+1]: o.append('')
open(f'Build/tools/video_sources/{slug}.md','w').write('\n'.join(o))
