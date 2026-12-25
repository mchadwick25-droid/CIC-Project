"""Which named primary text of each documented story, eras 6-10, is in the Library. Hand-made judgements; the script only lays them out."""
import csv,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from add import S,O,R,rows
W4={r['key']:r for r in csv.DictReader(open(O.parent/'W4/status.csv'))}
H=json.load(open(O/'scripts/held.json'))   # key -> [status, [files], note]
fi={}; 
for x in rows('findings.jsonl'):
  if x['status']!='withdrawn': fi.setdefault(x['item'],[]).append(x['severity'])
ok={x['item']:x for x in rows('examined-correct.jsonl')}
# Stories checked against something other than the primary text they name (a later history, or another witness)
NOTJUDGED={'anti-trinitarian-currents-servetus-polish-brethr#0'}   # the texts it depends on are not held
# Stories of killing, persecution, abuse, slavery, or an accusation against a named person: chosen first
SENS=set("""devotio x
lollardy#0 the-hussite-and-bohemian-brethren-movement#0 observant-reform-and-popular-preaching#0 rhineland-mysticism-and-the-friends-of-god#0 waldensians-in-the-alps#0
the-anabaptist-movements#0 the-anabaptist-movements#1 the-scottish-reformation-and-kirk#1 recusant-english-catholicism#0 recusant-english-catholicism#1 the-waldensian-reformed-union#0 the-society-of-jesus#1 tridentine-parish-renewal-borromean-milan#1 mission-born-christianities-kirishitan-japan-kon#0 orthodoxy-under-the-ottomans-parish-millet-and-n#1 st-thomas-christians-under-portuguese-pressure-d#0 st-thomas-christians-under-portuguese-pressure-d#1 philippine-catholicism#1 the-union-of-brest-and-ruthenian-greek-catholic-#0 the-kyiv-mohyla-orthodox-revival#0 russian-church-stoglav-to-nikon#0 czech-churches-last-century#0 ethiopian-christianity-gragn-to-fasilides#0 the-remonstrants-and-dort#0 carmelite-reform-and-spanish-mystics#0
the-quakers-religious-society-of-friends#2 radical-pietism-and-the-brethren-dunkers-ephrata#1 the-moravian-church-at-herrnhut#0 the-evangelical-awakening-in-new-england#0 the-old-believers#1 the-old-believers#2 port-royal-jansenism#1 shakers#0 shakers#1 camisard-prophetism#0 the-baptists#1 the-baptists#2 orthodoxy-under-the-ottomans-1650-1821#1 catholic-church-ancien-regime#0 russian-church-nikon-to-holy-synod#0 russian-church-nikon-to-holy-synod#1 philippine-catholicism-era-8#0
the-black-church-in-america#0 coptic-revival-under-cyril-iv#1 catholic-apostolic-church-irvingites#0 korean-catholic-origins#0 korean-catholic-origins#1 nineteenth-century-quakerism-separations#0 american-unitarianism-universalism-consolidations#1 ruthenian-greek-catholic-polotsk-to-galicia#0 philippine-catholicism-gomburza-to-aglipay#0 church-of-the-east-chaldean-consolidation#0 malagasy-christianity#0 east-african-christianity-uganda-martyrs#0 taiping-heavenly-kingdom#0 taiping-heavenly-kingdom#1 japanese-christianity-hidden-emergence-meiji#0 nineteenth-century-latin-american-catholicism#1 ethiopian-christianity-tewodros-to-menelik#0
the-sayfo-and-the-syriac-diaspora#0 the-russian-new-martyrs-and-the-catacomb-church#1 the-georgian-orthodox-church-restored#0 the-georgian-orthodox-church-restored#1 dispensational-prophecy-culture#1 the-mainline-century-liberal-and-neo-orthodox#1""".split())-{'devotio','x'}
assert not [k for k in SENS if k not in S],[k for k in SENS if k not in S]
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
    if k in NOTJUDGED: done='not_judged'
    sev=fi.get(k,[])+([W4F[k]] if k in W4F else [])
    res='' if done in('not_examined','not_judged') else 'faulty' if sev else 'correct'
    if k.startswith('the-huguenots#'): done='not_examined'; note='Already checked by W4, which prepared a correction; not repeated here.'
    out.append(dict(key=k,era=era,title=s['title'],named_primary=pr,match=st,library_files=' ; '.join(files),note=note,check=done,group='sensitive' if k in SENS else 'other' if done=='source_verified' else '',scope=(ok.get(k) or {}).get('scope','') or ('findings' if sev else ''),result=res,blocking=sev.count('blocking'),major=sev.count('major'),minor=sev.count('minor'),w4_status=W4[k]['status']))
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
