import json,sys
d=json.load(open('cic-website/data/world-census.json'));ms={m['id']:m for m in d['movements']}
full=sys.argv[1]=='-f'
for k in sys.argv[1+full:]:
    m=ms[k];print(f"\n### {k} | era {m['era']} | {m['name']} | {m['dates']} | {m['region']}")
    print(m.get('longDescription'))
    if full:
        for f in('teaser','shortDescription','why','relationsSummary','legacy','sourcing','floorNote','sources'):
            if m.get(f):print(f'[{f}]',m[f])
