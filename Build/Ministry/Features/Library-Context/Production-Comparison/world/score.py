import json,collections
K,PL=json.load(open('key_judge.json')); J={r:{x['item']:x for x in json.load(open(f'judge/out/{r}.json'))} for r in('1a','1b','2a','2b')}
if __name__=='__main__':
    print({r:len(v) for r,v in J.items()})
    for s in '12':
        for q,a,old,new in PL[s]:
            i=next(int(k.split('|')[1]) for k,v in K.items() if k[0]==s and v['kind']=='plant' and v['q']==q)
            side=next(x for x in 'XY' if K[f'{s}|{i}'][x]==a)
            for r in(s+'a',s+'b'):
                print('\n==',r,q,a,'| planted:',new[:70]); [print('   -',c['severity'],c['words'][:80],'|',c['what'][:110]) for c in J[r][i][side]['corrections']]
