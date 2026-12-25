"""status.csv: one status word per inventoried text, from what was read, and progress.json."""
import csv, json, re
from collections import Counter
from pathlib import Path
W = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4')
inv = list(csv.DictReader(open(W / 'inventory.csv')))
f = [json.loads(l) for l in open(W / 'findings.jsonl')]
ok = {json.loads(l)['item'] for l in open(W / 'examined-correct.jsonl')}
E9 = "the-black-church-in-america#0 the-black-church-in-america#1 the-salvation-army#0 the-missionary-movement-s-native-churches-seramp#1 the-missionary-movement-s-native-churches-seramp#2 latter-day-saints-lds#0 latter-day-saints-lds#1 latter-day-saints-lds#2 jehovah-s-witnesses-bible-students#0 christian-science#0 christian-science#1 oneida-community#0 korean-catholic-origins#0 korean-catholic-origins#1 laestadianism-and-the-nordic-revivals#0 catholic-church-long-nineteenth-century#0 victorian-church-of-england#0 victorian-church-of-england#1 nineteenth-century-methodism#0 nineteenth-century-methodism#1 nineteenth-century-baptists#0 east-african-christianity-uganda-martyrs#0 taiping-heavenly-kingdom#0 taiping-heavenly-kingdom#1 malagasy-christianity#0 japanese-christianity-hidden-emergence-meiji#0 ethiopian-christianity-tewodros-to-menelik#0 ethiopian-christianity-tewodros-to-menelik#1 plymouth-brethren-and-dispensational-formation#1 alaskan-mission-herman-veniaminov#0".split()
E10 = "azusa-street-and-early-pentecostalism#0 the-1904-07-revival-family-wales-mukti-india-pyo#1 the-east-african-revival-balokole#1 african-initiated-churches-harrist-aladura-zioni#0 the-chinese-church-indigenous-and-suffering#1 the-confessing-church#0 latin-american-base-communities#1 emigre-orthodoxy-and-the-paris-school#1 persecuted-church-worlds-of-the-communist-era-in#1 the-russian-new-martyrs-and-the-catacomb-church#1 iglesia-ni-cristo-the-way-international-unificat#0 branch-davidians-and-apocalyptic-splinters#0 the-sayfo-and-the-syriac-diaspora#0 modern-ethiopian-and-eritrean-christianity#0 african-diaspora-and-reverse-mission-churches-in#1 the-megachurch-and-seeker-movement#0 disciples-of-christ-and-independent-christian-churches#1 charismatic-renewal-and-the-jesus-movement#1 the-social-gospel#0 fundamentalism-1910-1970s#0".split()
LATE3 = {'nicene-visigothic-iberia', 'british-welsh-christianity', 'latin-africa-under-byzantium'}
THIN = {r['item'] for r in csv.DictReader(open(W / 'fault-rate/tally.csv')) if r['rated'] == 'yes' and int(r['confirmed']) * 3 < int(r['sentences'])}
NOSRC = {'the-reformed-cities-zurich-and-geneva', 'romanian-greek-catholic-church-1698-1815', 'the-kollyvades-and-greek-renewal', 'philippine-catholicism-twentieth-century', 'the-liturgical-movement'}
found = {}
for x in f: found[x['item']] = 'candidate_prepared' if x['status'] == 'candidate_prepared' or found.get(x['item']) == 'candidate_prepared' else x['status']
out = []
for r in inv:
    k, e = r['key'], int(r['era'])
    if 'Easter quarrel' in r['title']: s = 'not_examined'
    elif k in found: s = found[k]
    elif k in ok: s = 'examined' if k in THIN else 'source_verified'
    elif k in NOSRC: s = 'unresolved'
    elif r['kind'] == 'documented story' and e <= 8 or k in E9 or k in E10 or r['kind'] == 'map story': s = 'examined'
    elif k in ('gregory-of-tours', 'priscillian'): s = 'examined'
    elif r['kind'] == 'tradition' and e in (2, 3, 5, 6) and k not in LATE3 and r['standard'].startswith('Original'): s = 'examined'
    else: s = 'screened'
    out.append(dict(key=k, kind=r['kind'], era=e, title=r['title'], status=s,
        note='held: under blind review' if s == 'not_examined' else 'not every sentence was checked' if s == 'source_verified' else 'in the sample; no named source is held' if k in NOSRC else ''))
with open(W / 'status.csv', 'w', newline='') as o:
    w = csv.DictWriter(o, out[0].keys()); w.writeheader(); w.writerows(out)
c = Counter(r['status'] for r in out); print(c, sum(c.values()))
by = {}
for r in out: by.setdefault(r['era'], Counter())[r['status']] += 1
for e in sorted(by): print(e, dict(by[e]))
print(Counter((r['kind'], r['status']) for r in out))
import datetime
json.dump(dict(workstream='W4', updated_utc=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
    done=['inventory and screen of 1,199 texts', 'quotation match against the whole Library', 'documented stories, eras 1-8 read', 'documented stories, eras 9-10 sampled', '63 map stories read', '90 or so traditions of eras 2, 3, 5, 6 read', 'findings and corrections', 'six improved drafts', 'random samples with a fault rate: 30 people, 24 traditions, 12 councils', 'reviewer corrections to W4-018, 022, 039 and two drafts'],
    in_progress=[], remaining=['documented stories of eras 9 and 10 not in the sample', 'traditions and people outside the samples', 'the sentences of the sampled texts not reached (fault-rate/tally.csv)', 'a fresh source check of the six drafts'],
    blockers=[], counts=dict(c), findings=dict(Counter(x['severity'] for x in f)),
    paths=dict(findings='findings.jsonl', editorial='editorial.jsonl', correct='examined-correct.jsonl', corrections='corrections/Corrections.md', fault_rate='fault-rate/tally.csv', drafts='improved-drafts/', status='status.csv')),
    open(W / 'progress.json', 'w'), indent=1, ensure_ascii=False)
