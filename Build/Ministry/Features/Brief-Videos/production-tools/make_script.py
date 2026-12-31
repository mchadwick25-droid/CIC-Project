# Builds the isolated census from the narratives: body only (no title or subtitle), italics marks removed.
import json,re,sys,pathlib
S=pathlib.Path(__import__('os').environ['SCRATCH']); src=pathlib.Path(sys.argv[1])
M=[('pre-nicene-antioch','tradition')]
rows=[]
for f,k in M:
    b=[x.strip() for x in re.split(r'\n\s*\n',(src/f/'narrative.md').read_text().strip())]
    head=[b.pop(0)]
    if re.fullmatch(r'\*[^*]+\*',b[0]): head.append(b.pop(0))
    t=re.sub(r'\*([^*]+)\*',r'\1','\n\n'.join(b)); assert '*' not in t and '#' not in t and '[' not in t
    rows.append(dict(id=f,name=f,kind=k,longDescription=t)); print(f,k,len(t),'chars',len(t.split()),'words; not spoken:',head)
(S/'rec/cic-website/data/world-census.json').write_text(json.dumps(dict(movements=rows,eras=[]),ensure_ascii=False,indent=1))
