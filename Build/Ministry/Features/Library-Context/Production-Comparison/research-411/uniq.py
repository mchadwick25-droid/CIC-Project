import re,json,collections
def rows(s):
    t=open(f'{s}/brief/Research.md').read(); b=t[t.index('\n## Rows'):t.index('\n## Core of')]; src=dict()
    for l in t[t.index('## Sources held'):t.index('## Not held')].split('\n'):
        m=re.match(r'\| *(S\d+)',l)
        if m: src[m[1]]=(re.findall(r'[\w\-]+\.(?:txt|xml)',l),[c.strip() for c in l.split('|')][4])
    out=[]; how={}
    for l in t[t.index('## How each row was found'):].split('\n'):
        m=re.match(r'\| *(R\d+[^|]*)\|(.*)',l)
        if m:
            for r in re.findall(r'R\d+',m[1]): how[r]=m[2].strip(' |')
    for l in b.split('\n'):
        if re.match(r'\| *R\d+',l):
            c=[x.strip() for x in l.strip().strip('|').split(' | ')]; loc=next((x for x in c[3:] if re.search(r'S\d+',x) and re.search(r'\d{3,}',x)),''); fs=re.findall(r'[\w\-]+\.(?:txt|xml)',loc); ss=re.findall(r'\bS\d+',loc)
            ln=[(int(a),int(z or a)) for a,z in re.findall(r'(?<![\w.\-])(\d{3,6})(?:-(\d{3,6}))?(?![\w.])',re.sub(r'[\w\-]+\.(?:txt|xml)','',loc))]
            fs=fs or [f for x in ss for f in src.get(x,([],))[0]]
            out.append(dict(id=c[0],words=c[1],r=c[2],when=c[3],files=fs,lines=ln,src=ss,conf=next((x for x in c if re.match('Documented|Widely|Dominant|Contested|Inferential',x)),''),how=how.get(c[0],'')))
    return out,src
if __name__=='__main__':
    use=[json.loads(l) for l in open('B/out/use.jsonl')]; print(collections.Counter(u['kind'] for u in use))
    B,sb=rows('B'); A,sa=rows('A')
    for r in B:
        h={u['kind'] for u in use if u['kind']!='map' for f,l in u['places'] if f in r['files'] and str(l).split('-')[0].isdigit() and any(a-15<=int(str(l).split('-')[0])<=z+15 for a,z in r['lines'])}
        if h or re.search(r'lib\.py|meaning|context record|section map',r['how']): print(r['id'],sorted(h),'|',r['how'][:130],'|',r['r'][:170])
    for n,R,s in(('A',A,sa),('B',B,sb)): print(n,len(R),collections.Counter(r['conf'].split(':')[0].split(' (')[0] for r in R),collections.Counter(re.split(r'[ :,(]',s.get(r['src'][0],([],'?'))[1])[0] if r['src'] else '?' for r in R),'found by',collections.Counter(r['how'][:28] for r in R).most_common(8))
