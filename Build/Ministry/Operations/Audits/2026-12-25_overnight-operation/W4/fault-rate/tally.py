"""tally.csv and rates.json. 'confirmed' is the number of sentences of the main text whose content was seen in a source passage during this pass.
It was counted by hand, so read it as approximate. 'faulty' counts sentences with a finding. Run from the repo root, after build_findings.py."""
import csv, json, math, re
from pathlib import Path
R = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4'); W = R / 'fault-rate'
M = {m['id']: m for m in json.load(open('cic-website/data/world-census.json'))['movements']}
S = json.load(open(W / 'sample.json'))
CONF = {'abbess-bugga': 21, 'augustine-of-canterbury': 23, 'auxentius-of-durostorum': 11, 'avitus-of-vienne': 19, 'caesarius-of-arles': 9, 'columba': 20, 'dhuoda': 17,
 'dionysius-of-alexandria': 19, 'dionysius-of-tel-mahre': 16, 'eusebius-of-nicomedia': 26, 'fulgentius-of-ruspe': 10, 'heraclius': 5, 'hilary-of-poitiers': 14, 'hippolytus-of-rome': 11,
 'innocent-iii': 13, 'leo-of-rome': 17, 'leoba': 19, 'macrina-the-younger': 11, 'marcion-of-pontus': 13, 'martin-i-of-rome': 8, 'novatian': 13, 'pelagius': 11, 'philostorgius': 14,
 'philoxenus-of-mabbug': 15, 'possidius-of-calama': 11, 'theodora-wife-of-justinian': 13, 'theodore-of-tarsus': 14, 'tirechan': 9, 'vardan-mamikonian': 3, 'venantius-fortunatus': 9,
 'palestinian-church-pre-constantinian': 10, 'melitian-schism': 14, 'palestinian-ascetic-monasticism-early': 3, 'church-of-caucasian-albania': 2, 'gothic-and-vandal-homoian-christianity': 2,
 'cyrillo-methodian-slavic-christianity': 2, 'late-anglo-saxon-christianity': 3, 'armenian-cilicia': 3, 'maronite-christianity': 3, 'byzantine-church-palaiologan': 1,
 'carthusians-later-middle-ages': 13, 'lutheran-wittenberg-and-its-congregations': 2, 'schwenckfelders': 1, 'armenian-apostolic-church-era-8': 12, 'vietnamese-catholicism-to-1815': 6,
 'confessional-lutheran-revival-emigrations': 2, 'plymouth-brethren-and-dispensational-formation': 2, 'protestantism-in-latin-america': 7,
 'conference-of-carthage-411': 6, 'council-of-arles-314': 9, 'council-of-chalcedon-451': 9, 'council-of-dvin-609': 12, 'council-of-ephesus-431': 15, 'council-of-nicaea-325': 7, 'council-of-sardica-343': 7,
 'councils-of-ariminum-and-seleucia-359': 7, 'councils-of-rome-and-carthage-251': 12, 'first-council-of-constantinople-381': 9, 'second-council-of-constantinople-553': 8, 'third-council-of-toledo-589': 6}
OUT = {'cluniac-reform-monasticism': 'no source named; the fault rests on general knowledge', 'the-reformed-cities-zurich-and-geneva': 'no source named; the held ordinances were opened but settle no sentence',
 'romanian-greek-catholic-church-1698-1815': 'named books (Nilles, Bunea) not held', 'the-kollyvades-and-greek-renewal': 'no source named; none held on the quarrel itself',
 'philippine-catholicism-twentieth-century': 'named books (Youngblood, Moreno, Wiegele) not held', 'the-liturgical-movement': 'named books (Pecklers, Fenwick and Spinks, Hebert) not held; the held Beauduin does not have the 1909 address'}
def sentences(t):
    o = []
    for x in re.split(r'(?<=[.?!])["”’]?\s+(?=["“‘„A-Z0-9])', t.strip()):
        if o and re.search(r'(^|[\s(])(St|[A-Z])\.$', o[-1]): o[-1] += ' ' + x
        elif x.strip(): o.append(x)
    return len(o)
F = [json.loads(l) for l in open(R / 'findings.jsonl')]; new = [f for f in F if int(f['id'][3:]) > 47]
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / 2 / n; h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n); return round(100 * (c - h) / d), round(100 * (c + h) / d)
rows = []; rates = {}
for g, ks in (('people', S['people']), ('traditions', [t for _, t in S['traditions']]), ('councils', S['councils'])):
    for k in ks:
        ff = [f for f in new if f['item'] == k]
        rows.append(dict(group=g, item=k, era=M[k]['era'], sentences=sentences(M[k]['longDescription']), rated='no' if k in OUT else 'yes', confirmed=CONF.get(k, 0) if k not in OUT else '',
            faulty=len(ff), worst=min((f['severity'] for f in ff), key=['blocking', 'major', 'minor'].index) if ff else '', findings=' '.join(f['id'] for f in ff), note=OUT.get(k, '') or ('sentences 7 to 12 left out: they depend on a matter under blind review' if k == 'palestinian-church-pre-constantinian' else '')))
    r = [x for x in rows if x['group'] == g and x['rated'] == 'yes']; bad = [x for x in r if x['faulty']]; maj = [x for x in r if x['worst'] in ('major', 'blocking')]
    seen = sum(x['confirmed'] + x['faulty'] for x in r)
    rates[g] = dict(sampled=len(ks), rated=len(r), texts_with_fault=len(bad), percent=round(100 * len(bad) / len(r)), range95=wilson(len(bad), len(r)), texts_with_major_fault=len(maj), major_percent=round(100 * len(maj) / len(r)), major_range95=wilson(len(maj), len(r)),
        sentences=sum(x['sentences'] for x in r), sentences_checked=seen, sentences_faulty=sum(x['faulty'] for x in r))
with open(W / 'tally.csv', 'w', newline='') as o: c = csv.DictWriter(o, rows[0].keys()); c.writeheader(); c.writerows(rows)
json.dump(rates, open(W / 'rates.json', 'w'), indent=1); print(json.dumps(rates))
