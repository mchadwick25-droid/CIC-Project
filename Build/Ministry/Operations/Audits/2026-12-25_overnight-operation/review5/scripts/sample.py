import json,csv,random,collections
rows={r['item']:r for r in csv.DictReader(open('tally.csv'))}
fl={json.loads(l)['item'] for l in open('findings.jsonl')}
ec=collections.defaultdict(list)
for l in open('examined-correct.jsonl'):
    d=json.loads(l); ec[d['item']].append(d)
pool=collections.defaultdict(list)
for i,r in rows.items():
    if r['rated']=='yes' and i not in fl and i in ec: pool[int(r['era'])].append(i)
print({e:len(v) for e,v in sorted(pool.items())}, len(ec))
R=random.Random(20261225); pick=[]
for e in sorted(pool): pick+= [(e,x) for x in R.sample(sorted(pool[e]),1)]
rest=[(e,x) for e in sorted(pool) for x in sorted(pool[e]) if (e,x) not in pick]
pick+=R.sample(rest,5); pick.sort()
json.dump(pick,open('../controls_pick.json','w'))
for e,i in pick:
    print('\n=====',e,i,rows[i]['checked'],'of',rows[i]['sentences'])
    for d in ec[i]: print('  CHECKED:',str(d.get('claims_checked'))[:500],'|',d.get('source_file'),d.get('source_lines'))
