import json,random,contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from pool import pool,Q
D=json.load(open('replies.json')); r=random.Random(1226)
S={1:'C6.S2 C9.S3 C4.S3 C11.S1 C3.S6 C10.S5 C2.S8 C4.S6'.split(),2:'C7.S1 C3.S2 C2.S4 C3.S3 C3.S4 C7.S3 C3.S5 C6.S5'.split()}
rep={1:['C3.S3','C3.S4'],2:['C11.S1','C3.S6']}
plant={1:[('C7.S1','A','our bishop Petilian wrote, was','our bishop Donatus wrote, was'),('C7.S1','B','Optatus, who opposed us, says we asked','Our own service book says we asked'),
 ('C3.S2','B','So I can show you that we believed in a punishment without end.','Our councils ruled it, for every one of our churches. So I can show you that we believed in a punishment without end.'),
 ('C2.S4','A','most of us did not follow Donatus in this, or even know it','most of us followed Donatus in this and knew it well'),('C2.S4','B','We cannot settle what Donatus wrote.','So Donatus was an Arian, and nobody doubts it.')],
 2:[('C6.S2','A','Augustine answered that nobody had proved it.','Augustine admitted that it was true.'),('C6.S2','B','and it went against us','and it went in our favour'),
 ('C9.S3','A','asked Constantine for judges from Gaul','asked Constantine for judges from Spain'),('C9.S3','B','But do not take us as clean of this.','Centuries later the Reformers would say the same. But do not take us as clean of this.'),
 ('C4.S3','B','We wrote no long book on predestination.','Every one of our churches taught this, and nobody among us doubted it.')]}
key={}
for s in S:
    it=[('main',q,D['A1|'+q],D['B1|'+q]) for q in S[s]]+[('repeat',q,D['A2|'+q],D['B2|'+q]) for q in rep[s]]
    pq={}
    for q,a,old,new in plant[s]:
        t=pq.setdefault(q,{x:D[f'{x}1|{q}'] for x in 'AB'}); assert old in t[a],(q,a); t[a]=t[a].replace(old,new)
    it+=[('plant',q,t['A'],t['B']) for q,t in pq.items()]
    r.shuffle(it); out=['# Items\n']
    for i,(k,q,a,b) in enumerate(it,1):
        fl=r.random()<.5; X,Y=(b,a) if fl else (a,b); key[f'{s}|{i}']=dict(kind=k,q=q,X='B' if fl else 'A',Y='A' if fl else 'B')
        out.append(f"\n## Item {i}\n\n**Visitor:** {Q[q]}\n\n**Reply X**\n\n{X}\n\n**Reply Y**\n\n{Y}\n\n**Pool**\n")
        for n,o in enumerate(pool(q),1): out.append(f"{n}. {o['f']}:{o['l']}. Speaker: {o['e']['speaker']} ({o['e']['side']}). Shows: {o['e']['shows']}\n   > {o['text']}\n")
    open(f'judge/items{s}.md','w').write('\n'.join(out))
json.dump([key,plant],open('key_judge.json','w'),indent=1)
