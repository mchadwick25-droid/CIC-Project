import csv,json,random,collections,os
W='/tmp/claude-0/s/476904013582/scratchpad/we/'; T='/tmp/claude-0/s/476904013582/scratchpad/txt/'
rows=[r for r in csv.DictReader(open(W+'tally.csv')) if r['status']=='examined']
pool=collections.defaultdict(list)
for r in rows:
    if r['faults']=='0' and r['item']!='polycarp-of-smyrna' and 'polycrates' not in r['item'] and 'irenaeus' not in r['item']: pool[int(r['era'])].append(r['item'])
print({e:len(v) for e,v in sorted(pool.items())})
R=random.Random(20261225); pick=[(e,R.choice(sorted(pool[e]))) for e in sorted(pool)]
rest=[(e,x) for e in sorted(pool) for x in sorted(pool[e]) if (e,x) not in pick]; pick+=R.sample(rest,12-len(pick)); pick.sort()
d={r['item']:r for r in rows}
for e,i in pick: print(e,i,d[i]['sentences'],d[i]['found_in_source'],os.path.exists(T+i+'.txt'))
json.dump(pick,open(W+'pick.json','w'))
