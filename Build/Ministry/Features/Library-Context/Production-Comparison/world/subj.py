import sqlite3,contextlib,io,json,re,collections,subprocess
with contextlib.redirect_stdout(io.StringIO()): from pool import pool,Q,P
d=sqlite3.connect('file:/tmp/claude-0/s/345617649276/scratchpad/w/p1/lib.sqlite?mode=ro',uri=True)
print([r[1] for r in d.execute('pragma table_info(citation)')],[r[1] for r in d.execute('pragma table_info(edition)')])
import yaml
shelf={r['source_file'].split('/')[-1] for r in yaml.safe_load(open('/home/user/CIC-Project/cic/corpus-map/donatism.yaml'))['works']} if 'works' in open('/home/user/CIC-Project/cic/corpus-map/donatism.yaml').read(3000) else set(re.findall(r'[\w\-]+\.(?:txt|xml)',open('/home/user/CIC-Project/cic/corpus-map/donatism.yaml').read()))
E={r[0]:r for r in d.execute('select * from edition')}; col=[r[1] for r in d.execute('pragma table_info(edition)')]; fi=[i for i,c in enumerate(col) if 'file' in c][0]
C=collections.defaultdict(list); cc=[r[1] for r in d.execute('pragma table_info(citation)')]
for r in d.execute('select * from citation'):
    r=dict(zip(cc,r)); C[r.get('thing_id')].append(r)
k='edition_id'
tot=hit=0; allp=0; rows=[]
for q in Q:
    ids=[r[0] for r in d.execute("select from_id from relation where type='bears on' and to_id=?",('Q:'+q,))]
    ps=[(E[c[k]][fi].split('/')[-1],c) for i in ids for c in C[i] if c[k] in E]
    mine=[(f,c) for f,c in ps if f in shelf]
    pl=pool(q); h=[o for o in pl if any(f==o['f'] and int(c['first_line'])-15<=o['l']<=int(c['last_line'] or c['first_line'])+15 for f,c in mine)]
    tot+=len(pl);hit+=len(h); print(q,'linked passages, whole Library',len(set(ids)),'| on the Donatist shelf',len({(f,str(c)) for f,c in mine}),'| of',len(pl),'pool passages,',len(h),[ ''.join(o['s'])+' '+o['e']['shows'][:60] for o in h][:3])
print(tot,hit,len(shelf))

for f in('optatus_against-the-donatists.txt','tyconius_liber-regularum_burkitt1894.txt','npnf104_augustine-anti-manichaean-anti-donatist.xml','monumenta-vetera-donatistarum_migne-pl8.txt','augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt'):
    e=[i for i,r in E.items() if r[fi]==f or r[fi].endswith(f)]
    ls=[r[0] for r in d.execute("select distinct c.thing_id from citation c join relation r on r.from_id=c.thing_id where r.type='bears on' and c.edition_id=?",(e[0],))]
    print(f[:45],'passages with a subject:',len(ls))
i=[r[0] for r in d.execute("select from_id from relation where type='bears on' and to_id='Q:C3.S2'")][:3]
for x in i: print(x,d.execute("select words from statement where thing_id=?",(x,)).fetchone(),[(E[c[k]][fi],c['first_line']) for c in C[x]][:1])
