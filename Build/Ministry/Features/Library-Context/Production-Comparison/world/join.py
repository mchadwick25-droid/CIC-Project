import json,glob,re,yaml,collections,contextlib,io,sqlite3
with contextlib.redirect_stdout(io.StringIO()): from pool import pool,Q
R='/home/user/CIC-Project/'; rec={}; src={}
for f in glob.glob(R+'records/don/*/*.md'):
    t=open(f).read(); m=re.match(r'---\n(.*?)\n---(.*)',t,re.S); d=yaml.safe_load(m[1]); rec[d['id']]=(d,t)
    if d['record_type']=='source': src[d['id']]=set(re.findall(r'[\w\-]+\.(?:txt|xml)',t))
def ptr(i):
    if i not in rec: return []
    d,t=rec[i]; fs=set(re.findall(r'[\w\-]+\.(?:txt|xml)',t))
    for s in d.get('sources') or []: fs|=src.get(s.get('source_id'),set()) if isinstance(s,dict) else set()
    ns=[(int(a),int(b or a)) for a,b in re.findall(r'lines? (\d{2,6})(?:\s*(?:-|to)\s*(\d{2,6}))?',t)]+[(int(a),int(a)) for a in re.findall(r'(?:txt|xml):(\d{2,6})',t)]
    return [(f,a,b) for f in fs for a,b in ns]
def cell(q):
    c,s=q.split('.'); d=json.load(open(R+f'Build/Ministry/Features/Question-Coverage/Coverage-Maps/{c}-coverage.json')); out=[]
    def find(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='don' and isinstance(v,dict): return v.get('cells',v)
            for v in o.values():
                r=find(v)
                if r: return r
    return (find(d) or {}).get(s,{})
db=sqlite3.connect('file:/tmp/claude-0/s/345617649276/scratchpad/w/p1/lib.sqlite?mode=ro',uri=True)
def lnk(q): return [(f.split('/')[-1],int(a),int(b or a)) for f,a,b in db.execute("select e.file,c.first_line,c.last_line from relation r join citation c on c.thing_id=r.from_id join edition e on e.edition_id=c.edition_id where r.type='bears on' and r.to_id=?",('Q:'+q,))]
near=lambda o,L:any(f==o['f'] and a-15<=o['l']<=b+15 for f,a,b in L)
T=collections.Counter()
for q in Q:
    c=cell(q); s=json.dumps(c); ids=set(re.findall(r'don\.[a-z]+\.[a-z0-9\-]+',s)); rp=[p for i in ids for p in ptr(i)]
    mp=[]
    def w(o):
        if isinstance(o,dict):
            if o.get('file') and o.get('line'):
                n=re.findall(r'\d+',str(o['line'])); mp.append((str(o['file']).split('/')[-1],int(n[0]),int(n[-1])))
            [w(v) for v in o.values()]
        elif isinstance(o,list): [w(v) for v in o]
    w(c); mp+=[(f,int(a),int(a)) for f,a in re.findall(r'([\w\-]+\.(?:txt|xml))[ ,:(]*(?:line |L)?(\d{2,6})',s)]
    qp=lnk(q); 
    for o in pool(q):
        T['pool']+=1; a,b,d=near(o,rp),near(o,mp),near(o,qp); T['records']+=a;T['coverage map']+=b;T['question links']+=d;T['any']+=a or b or d
allrec=[p for i in rec for p in ptr(i)]; T['any don record at all']=sum(near(o,allrec) for q in Q for o in pool(q))
print(T)
c=collections.Counter(); ref=collections.Counter()
for p in glob.glob(R+'Build/Ministry/Features/Question-Coverage/Repository/0[1-6]*.yaml'):
    d=yaml.safe_load(open(p))
    for x in d.get('questions') or d.get('additions') or []:
        m=re.search(r'CANON ([CF]\d?-[IEPT])',str(x.get('ref'))); c['with canon cell' if m else 'without']+=1
print(c)
d=yaml.safe_load(open(R+'cic/corpus-map/donatism.yaml')); L=next(v for v in d.values() if isinstance(v,list)); print(collections.Counter(r['role'] for r in L), collections.Counter(bool(r.get('voice_of')) for r in L))
t=rec['don.term.traditor-traditio'][0]; print(list(t)); print({k:(t[k] if len(str(t[k]))<300 else str(t[k])[:200]) for k in t if k in('forms','original','language','headword','term','plain','false_friends','surface_forms','aliases')})
print(db.execute("select count(distinct from_id) from relation where type='bears on'").fetchone(), db.execute("select count(*) from (select to_id from relation where type='bears on' group by 1)").fetchone())
