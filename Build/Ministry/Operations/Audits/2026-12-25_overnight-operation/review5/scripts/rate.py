import csv,json,math,collections
W='/tmp/claude-0/s/476904013582/scratchpad/wd/'
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=p+z*z/2/n; h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n); return (c-h)/d,(c+h)/d
rated=[r for r in csv.DictReader(open(W+'tally.csv')) if r['rated']=='yes']
fl={json.loads(l)['item'] for l in open(W+'findings.jsonl')}
print(len(rated),len(fl)); P=203-34
for name,base,k in (('any',34,2),('serious',13,1)):
    lo,hi=wil(k,15); print(name,[round(100*(base+P*x)/203) for x in (k/15,lo,hi)], 'floor',round(100*base/203))
pool=collections.Counter(int(r['era']) for r in rated if r['item'] not in fl); print(pool)
smp=collections.Counter(json.loads(l)['era'] for l in open('/home/user/CIC-Project/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/review5/controls.jsonl'))
print('weighted extra: era4',pool[4]/smp[4],'era6',pool[6]/smp[6]); print('W4 7/18',wil(7,18))
