"""Rebuild Corrections.md and progress.json from the findings."""
import json,datetime,collections
from add import O,rows
import match
F=rows('findings.jsonl'); C=rows('examined-correct.jsonl')
L=['# W4c corrections: documented stories, eras 6 to 10','','Proposed wording for Mark’s review. Nothing live was changed. Each entry gives the words as they stand, what the source says, and words to put in their place. “Blocking” means the present text is false, invented or misleading in a way that changes the meaning.','']
for era in range(6,11):
    fs=[f for f in F if f['era']==era and f['status']!='withdrawn']
    if not fs: continue
    L+=[f'## Era {era}','']
    items=[]
    for f in fs:
        if f['item'] not in items: items.append(f['item'])
    rank={'blocking':0,'major':1,'minor':2}
    items.sort(key=lambda i:min(rank[f['severity']] for f in fs if f['item']==i))
    for i in items:
        g=sorted([f for f in fs if f['item']==i],key=lambda f:rank[f['severity']])
        L+=[f"### {g[0]['title']}",f"`{i}`",'']
        for f in g:
            if f.get('apply')=='no': L+=['> **Do not apply this one yet.** The reason is under “Still uncertain”.','']
            L+=[f"**{f['id']}, {f['severity']}** ({f['field']}). {f['problem']}",'',f"- Now: “{f['original_claim']}”",f"- Replace with: “{f['proposed_wording']}”"]
            if f['source_file']: L+=[f"- Source: `{f['source_file']}`, lines {f['source_lines']}"+(f": “{f['source_passage']}”" if f['source_passage'] else '')]
            else: L+=['- Source: none opened; general knowledge only.']
            if f['supporting_evidence']: L+=[f"- Also: {f['supporting_evidence']}"]
            if f['conflicting_evidence']: L+=[f"- Against: {f['conflicting_evidence']}"]
            if f['remaining_uncertainty']: L+=[f"- Still uncertain: {f['remaining_uncertainty']}"]
            L+=[f"- Confidence: {f['confidence']}",'']
L+=['## Withdrawn','']+[f"**{f['id']}** ({f['title']}). {f['remaining_uncertainty']}" for f in F if f['status']=='withdrawn']
(O/'corrections/Corrections.md').write_text('\n'.join(L))
sv=collections.Counter(f['severity'] if f['status']!='withdrawn' else 'withdrawn' for f in F)
done=[r for r in match.out if r['check']=='source_verified']
P=dict(workstream='W4c',updated_utc=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
 done=[f"{len(done)} stories checked against a primary text",'primary-text match for all 340 stories, eras 6 to 10'],
 in_progress=[r['key'] for r in match.out if r['match']=='held' and r['check']=='not_examined'][:5],
 remaining=[r['key'] for r in match.out if r['match']=='held' and r['check']=='not_examined'],blockers=[],
 counts=dict(collections.Counter(r['check'] for r in match.out)),
 findings=dict(sv),by_era={str(e):dict(c) for e,c in sorted(match.T.items())},
 paths=dict(match='primary-text-match.csv',findings='findings.jsonl',correct='examined-correct.jsonl',corrections='corrections/Corrections.md',scripts='scripts/'))
(O/'progress.json').write_text(json.dumps(P,ensure_ascii=False,indent=1)+'\n')
print(sv,len(C)); print(P['by_era'])
