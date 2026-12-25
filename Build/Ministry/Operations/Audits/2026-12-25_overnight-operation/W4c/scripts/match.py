"""Which named primary text of each documented story, eras 6-10, is in the Library. Hand-made judgements; the script only lays them out."""
import csv,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from add import S,O,R,rows
W4={r['key']:r for r in csv.DictReader(open(O.parent/'W4/status.csv'))}
H=json.load(open(O/'scripts/held.json'))   # key -> [status, [files], note]
fi={}; 
for x in rows('findings.jsonl'): fi.setdefault(x['item'],[]).append(x['severity'])
ok={x['item']:x for x in rows('examined-correct.jsonl')}
out=[]
for k,(era,s) in S.items():
    if era<6: continue
    pr=' | '.join(q['work'] for q in s['sources'] if q.get('type')=='primary')
    st,files,note=H.get(k,['not_held',[],'No file for the named primary text was found by file name, author, title and corpus-map bucket.'])
    if W4[k]['status'] in('source_verified',): done='verified by W4'
    elif k in fi or k in ok: done='source_verified'
    elif st=='held': done='not_examined'
    else: done='not_examined'
    for f in files: assert (R/'cic/texts'/f).exists(),(k,f)
    sev=fi.get(k,[])
    res='' if done=='not_examined' else 'faulty' if sev else 'correct'
    out.append(dict(key=k,era=era,title=s['title'],named_primary=pr,match=st,library_files=' ; '.join(files),note=note,check=done,scope=(ok.get(k) or {}).get('scope','') or ('findings' if sev else ''),result=res,blocking=sev.count('blocking'),major=sev.count('major'),minor=sev.count('minor'),w4_status=W4[k]['status']))
with open(O/'primary-text-match.csv','w',newline='') as f:
    w=csv.DictWriter(f,out[0].keys());w.writeheader();w.writerows(out)
from collections import Counter
T={}
for r in out:
    c=T.setdefault(r['era'],Counter()); c['stories']+=1; c[r['match']]+=1
    if r['check']=='source_verified':
        c['checked']+=1; c[r['result']]+=1
        if r['blocking'] or r['major']: c['serious']+=1
if __name__=='__main__':
    for e in sorted(T): print(e,dict(T[e]))
    print('unchecked held:',[r['key'] for r in out if r['match']=='held' and r['check']=='not_examined'])
    print('checked but not marked held:',[r['key'] for r in out if r['match']!='held' and r['check']=='source_verified'])
