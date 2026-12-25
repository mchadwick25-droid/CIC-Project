"""Append findings and correct items. Import F(...) and C(...). Checks that original_claim is really in the story."""
import json,re,sys
from pathlib import Path
R=Path(__file__).resolve().parents[7]
O=Path(__file__).resolve().parents[1]
d=json.load(open(R/'cic-website/data/world-census.json'))
S={f"{m['id']}#{i}":(m['era'],s) for m in d['movements'] for i,s in enumerate(m.get('documentedStories') or [])}
def rows(p):
    p=O/p
    return [json.loads(l) for l in open(p)] if p.exists() else []
def save(p,r): (O/p).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in r))
def key(k):
    m=[x for x in S if x==k] or [x for x in S if x.startswith(k.split('#')[0]) and x.endswith('#'+k.split('#')[1])]
    assert len(m)==1,(k,m); return m[0]
def F(k,claim,problem,typ,sev,file,lines,passage,fix,support='',conflict='',conf='Documented',unc='',known='new',status='candidate_prepared'):
    k=key(k); era,s=S[k]
    nq=lambda x:x.replace('’',"'").replace('‘',"'")
    where=[f for f in('title','teaser','text','caveat','when') if nq(claim) in nq(s.get(f,''))]
    assert where,('claim not in story',k,claim)
    i=nq(s[where[0]]).index(nq(claim)); claim=s[where[0]][i:i+len(claim)]   # exact characters of the story
    assert file=='' or (R/file).exists(),file
    r=rows('findings.jsonl')
    if any(x['item']==k and x['original_claim']==claim for x in r): return
    n='W4c-%03d'%(len(r)+1)
    r.append(dict(id=n,world='church-family-tree',era=era,item=k,title=s['title'],field=where[0],original_claim=claim,problem=problem,defect_type=typ,severity=sev,source_file=file,source_lines=lines,source_passage=passage,supporting_evidence=support,conflicting_evidence=conflict,proposed_wording=fix,confidence=conf,remaining_uncertainty=unc,dependencies='',known_or_new=known,status=status,candidate_file='corrections/Corrections.md'))
    save('findings.jsonl',r); print(n,sev,k)
def C(k,claims,file,lines,note,scope='full'):
    k=key(k); era,s=S[k]
    assert (R/file).exists(),file
    r=[x for x in rows('examined-correct.jsonl') if x['item']!=k]
    r.append(dict(item=k,era=era,title=s['title'],claims_checked=claims,source_file=file,source_lines=lines,note=note,scope=scope))
    save('examined-correct.jsonl',r); print('ok',k)
