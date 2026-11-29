"""Era 1 river cards and the Palestinian card: write the checked fields into the census and the Africa origin record."""
import json, re
P = 'cic-website/data/world-census.json'
A = 'Build/Ministry/Operations/Audits/2026-11-29_era1-river-cards/'
B = 'Build/Ministry/Operations/Audits/2026-11-29_river-cards/library/'
raw = open(P).read()
d = json.loads(raw)
files = {0: B + 'river-early-church.new.layout.json', 1: A + 'river-syriac-east.v2.layout.json',
         3: B + 'river-greek-east.new.layout.json', 4: B + 'river-africa.new.layout.json',
         5: B + 'river-latin-west.new.layout.json', 80: A + 'river-non-nicene.v2.layout.json'}
cards = [json.load(open(files[k])) for k in sorted(files)]
for c in cards:
    if c['lane'] == 0: c['title'] = 'The First Churches'
d['riverCards'] = cards
M = {m['id']: m for m in d['movements']}
m = M['palestinian-church-pre-constantinian']
L = json.load(open(A + 'palestinian-church-pre-constantinian.layout.json'))
for k in ['shortDescription', 'briefSources', 'timeline', 'uncertain']: m[k] = L[k]
m['dates'] = L['dates']
txt = open(A + 'Card_Edits_palestinian-church-pre-constantinian.md').read()
blk = txt.split('**`modernWorks` (new on the entry)**')[1].split('```json\n')[1].split('\n```')[0]
m['modernWorks'] = json.loads(blk)
ind = 1 if raw.startswith('{\n ') and not raw.startswith('{\n  ') else 2
open(P, 'w').write(json.dumps(d, ensure_ascii=False, indent=ind) + '\n')

H = 'cft-website/index.html'
h = open(H).read()
old = "The church at Alexandria grew from the first churches; it is first seen clearly late in the second century. Its founding is obscure. The tradition that Mark founded it is reported by Eusebius as something people say."
new = "The church at Alexandria grew from the first churches. They say, Eusebius writes, that Mark was the first sent to Egypt and first set up churches in Alexandria. Eusebius writes that Annianus succeeded Mark in charge of the church there in the eighth year of Nero. He names the bishops after Annianus, but until the reign of Commodus he gives only their names and how long each held office. In the first year of Commodus, Julian became bishop. About that time, Eusebius writes, Pantaenus had charge of the school of the faithful in Alexandria."
assert h.count(old) == 1
open(H, 'w').write(h.replace(old, new))
print('ok', [c['id'] for c in cards], m['dates'])
