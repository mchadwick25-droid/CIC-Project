import json,re,random
X='/tmp/claude-0/s/345617649276/scratchpad/exp/'; n=lambda s:re.sub(r'\W+','',re.sub(r'<[^>]+>','',s).lower())
Q=json.load(open(X+'questions.json')); P={}; cache={}
def lines(f):
    if f not in cache: cache[f]=open(X+'A/cic/texts/'+f,errors='replace').read().split('\n')
    return cache[f]
for s in 'AB':
    for w in '123':
        for q in json.load(open(X+f'{s}/out/w{w}.json')):
            i='C3.S3' if q['id']=='C3.S1' else q['id']; un=0
            for e in q['evidence']:
                e['file']=e['file'].split('/')[-1]
                L=lines(e['file'])
                e['ok']=n(e['words'])[:60] in n(' '.join(L[max(0,e['line']-4):e['line']+12])); un+=not e['ok']
            P[f"{s}{2 if w=='3' else 1}|{i}"]=q
            print(s+w,i,q['verdict'],len(q['evidence']),'unmatched',un,'words',len(q['record'].split()))
json.dump(P,open(X+'pieces.json','w'),ensure_ascii=False,indent=1); print(len(P))
