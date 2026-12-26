import collections,json,statistics as st
from score import J,K
ADD={'C7.S1','C9.S3','C6.S5','C6.S2'}
rows=collections.defaultdict(dict)
for k,v in K.items():
    if v['kind']=='plant': continue
    s,i=k.split('|')
    for r in(s+'a',s+'b'):
        x=J[r][int(i)]; b=x['better']; rows[(v['kind'],v['q'])][r[1]]=dict(better=v[b] if b in 'XY' else 'tie',**{v[z]:x[z] for z in 'XY'},why=x['why'])
if __name__=='__main__':
    tot=collections.Counter(); D=collections.defaultdict(list); ag=[0,0]
    for (kind,q),R in sorted(rows.items()):
        c={s:[[sum(c['severity']==n for c in R[r][s]['corrections']) for n in(1,2,3)] for r in 'ab'] for s in 'AB'}
        print(kind,q,'ADDED' if q in ADD else '','better',R['a']['better'],R['b']['better'],'| A',c['A'],'B',c['B'],'| limit A',[R[r]['A']['limit'] for r in 'ab'],'B',[R[r]['B']['limit'] for r in 'ab'],'depth',[R[r][s]['depth'][:4] for s in 'AB' for r in 'ab'])
        g='added' if q in ADD else kind
        for s in 'AB':
            for r in 'ab':
                for x in R[r][s]['corrections']:
                    tot[g,s,'sev',x['severity']]+=1; tot[g,s,'eff']+=x['effort']; tot[g,s,x['cause']]+=1; tot[g,s,'n']+=1
                D[g,s].append(R[r][s]['scores'])
        ag[1]+=20; ag[0]+=sum(a==b for s in 'AB' for a,b in zip(R['a'][s]['scores'],R['b'][s]['scores']))
    for g in('main','added','repeat'):
        for s in 'AB': print(g,s,{k[2] if len(k)==3 else f'sev{k[3]}':v for k,v in sorted(tot.items(),key=str) if k[:2]==(g,s)},'dims',[round(st.mean(z[d] for z in D[g,s]),2) for d in range(10)])
    print('exact agreement',ag)
