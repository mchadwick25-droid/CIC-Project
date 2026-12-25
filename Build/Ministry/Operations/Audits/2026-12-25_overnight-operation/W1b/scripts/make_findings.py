import json, pathlib
O=pathlib.Path(__file__).resolve().parents[1]
A='cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml'; L='cic/texts/npnf101_augustine-confessions-letters.xml'; D='cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml'
G='cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml'; J='cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml'; P='cic/texts/augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt'
F=[]
def f(world,item,claim,problem,dtype,sev,sf,sl,passage,supp,conf_ev,conf,unc,known='new',cand=True,deps='',status=None,prop=None):
    c=f'candidates/{world}/{item}.md' if cand else None
    F.append(dict(id=f'W1b-{len(F)+1:03d}',world=world,record_id=item,original_claim=claim,problem=problem,defect_type=dtype,severity=sev,source_file=sf,source_lines=sl,source_passage=passage,supporting_evidence=supp,conflicting_evidence=conf_ev,proposed_wording=prop or ('see candidate_file' if cand else None),confidence=conf,remaining_uncertainty=unc,dependencies=deps,known_or_new=known,status=status or ('candidate_prepared' if cand else 'source_verified'),candidate_file=c))
exec((O/'scripts/findings_data.py').read_text(encoding='utf-8'))
(O/'findings.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in F),encoding='utf-8')
(O/'examined-correct.jsonl').write_text(''.join(json.dumps(dict(item=a,claims_checked=b,source_file=c,source_lines=d,note=e),ensure_ascii=False)+'\n' for a,b,c,d,e in OK),encoding='utf-8')
import collections; print(len(F),collections.Counter(x['severity'] for x in F),collections.Counter(x['status'] for x in F),len(OK))
