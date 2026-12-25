import json, pathlib
O=pathlib.Path(__file__).resolve().parents[1]
A='cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml'; L='cic/texts/npnf101_augustine-confessions-letters.xml'; D='cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml'
G='cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml'; J='cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml'; P='cic/texts/augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt'
F=[]
def f(world,item,claim,problem,dtype,sev,sf,sl,passage,supp,conf_ev,conf,unc,known='new',cand=True,deps='',status=None,prop=None):
    c=f'candidates/{world}/{item}.md' if cand else None
    F.append(dict(id=f'W1b-{len(F)+1:03d}',world=world,record_id=item,original_claim=claim,problem=problem,defect_type=dtype,severity=sev,source_file=sf,source_lines=sl,source_passage=passage,supporting_evidence=supp,conflicting_evidence=conf_ev,proposed_wording=prop or ('see candidate_file' if cand else None),confidence=conf,remaining_uncertainty=unc,dependencies=deps,known_or_new=known,status=status or ('candidate_prepared' if cand else 'source_verified'),candidate_file=c))
exec((O/'scripts/findings_data.py').read_text(encoding='utf-8'))
REV={'W1b-013':'major','W1b-061':'major','W1b-155':'major','W1b-157':'minor'}  # reviewer's grade, accepted after re-reading
HELD={'W1b-071','W1b-072','W1b-123'}
for x in F:
    if x['id'] in REV: x['severity']=REV[x['id']]; x['remaining_uncertainty']+=' Two grades: mine was %s, the reviewer\'s is %s, which I accept.'%('major' if x['id']=='W1b-157' else 'blocking',REV[x['id']])+''
    if x['id'] in HELD:
        x['status']='source_verified'; x['candidate_file']=None
        x['proposed_wording']='held for Mark: held-for-mark/don/%s.md. It concerns self-chosen death, so the spoken wording must fit the Facilitator\'s safety rules.'%x['record_id']
    if x['id'] in('W1b-032','W1b-129'): x['remaining_uncertainty']='Whether these acts are a Donatist text is disputed; Ruinart prints another form (ruinart_acta-martyrum-sincera, 43108-43119; 43435-43456).'
    if x['id'] in('W1b-026','W1b-028'): x['remaining_uncertainty']+=' The records call this a funeral sermon; its opening suggests a yearly day (PL50, 40-60), so the candidates say only "sermon". gallic.figure.honoratus still says funeral.'
(O/'findings.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in F),encoding='utf-8')
(O/'examined-correct.jsonl').write_text(''.join(json.dumps(dict(item=a,claims_checked=b,source_file=c,source_lines=d,note=e),ensure_ascii=False)+'\n' for a,b,c,d,e in OK),encoding='utf-8')
import collections; print(len(F),collections.Counter(x['severity'] for x in F),collections.Counter(x['status'] for x in F),len(OK))
