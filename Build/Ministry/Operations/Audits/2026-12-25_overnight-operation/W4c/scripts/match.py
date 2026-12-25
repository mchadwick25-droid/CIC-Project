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
# Stories checked against something other than the primary text they name (a later history, or another witness)
W4F={'byzantine-church-palaiologan#1':'major','latin-papal-church-avignon-to-lateran-v#0':'minor'}   # confirmed here in the main, but W4 found one fault in each
LATER={'the-union-of-brest-and-ruthenian-greek-catholic-#1','ruthenian-greek-catholic-polotsk-to-galicia#0','old-catholic-churches-union-of-utrecht#1','armenian-cilicia-after-the-kingdom#0','franciscan-order-era-6#0','the-russian-new-martyrs-and-the-catacomb-church#1','plymouth-brethren-and-dispensational-formation#1','the-sunday-school-and-bible-institute-movement#0','japanese-christianity-hidden-emergence-meiji#0','church-of-the-east-chaldean-consolidation#0','catholic-church-long-nineteenth-century#2','orthodoxy-under-the-ottomans-1650-1821#1','coptic-revival-under-cyril-iv#1','haitian-church-rupture-to-concordat#0','the-optina-elders-and-russian-ascetic-renewal#0','the-moravian-church-at-herrnhut#0','philippine-catholicism-era-8#0','philippine-catholicism-era-8#1','russian-church-nikon-to-holy-synod#0','early-american-unitarians-universalists#0','restoration-georgian-church-of-england#1','nineteenth-century-quakerism-separations#0','taiping-heavenly-kingdom#0'}
AUTO='Checked. The named text, or a full printing of it, was opened.'
used={}
for x in rows('findings.jsonl')+rows('examined-correct.jsonl'):
    if x.get('source_file'): used.setdefault(x['item'],[]).append(x['source_file'].split('/')[-1])
for k,fs in used.items():
    if k not in H or H[k][0]=='not_held':
        H[k]=['uncertain' if k in LATER else 'held',sorted(set(fs)),'The named text is not held. Checked against another account, named here.' if k in LATER else AUTO]
import glob
for l in open(O/'scripts/held_more.txt'):
    if '|' not in l: continue
    k,st,fs,note=l.rstrip('\n').split('|')
    if k in used: continue
    fl=[]
    for g in fs.split(';'):
        if g: 
            hit=[Path(p).name for p in glob.glob(str(R/'cic/texts'/g))]; assert hit,(k,g); fl+=hit
    assert k in S,k
    H[k]=[st,fl,note or 'No file found by title, author and names in the story.']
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
    sev=fi.get(k,[])+([W4F[k]] if k in W4F else [])
    res='' if done=='not_examined' else 'faulty' if sev else 'correct'
    if k.startswith('the-huguenots#'): done='not_examined'; note='Already checked by W4, which prepared a correction; not repeated here.'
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
