"""Inventory and risk screen of every published Church Family Tree text. Run from the repo root."""
import csv, hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, '.')
from engine.m1.profile_readability import grade_profile_text
OUT = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4')
CFT = Path('Build/Ministry/Features/Church-Family-Tree')
d = json.load(open('cic-website/data/world-census.json'))
tree = json.load(open('cft-website/audio/tree/manifest.json'))
doc = json.load(open('cft-website/audio/docstories/manifest.json'))
ledger = (CFT / 'Story-Ledger.md').read_text()
kit = {i for i, s in re.findall(r'\(`([^`]+)`\) \| \w[\w -]* \| (\d+)', ledger)}
audits = Path('Build/Ministry/Operations/Audits')
base = {l.strip() for l in open('tools/narrated_readability_baseline.txt') if l.strip()}
ERA_ENDS = [e['dates'] for e in d['eras']]
sha = lambda t: hashlib.sha256(t.encode()).hexdigest()
LAST = {}   # movement id -> last dated audit folder whose name or files carry the id
for p in audits.glob('2026-*'):
    if 'overnight' in p.name: continue
    for f in (p.rglob('*') if p.is_dir() else [p]):
        if f.is_file():
            LAST.setdefault(f.name.split('.')[0], set()).add(p.name[:10])

def L(x):
    return x if isinstance(x, list) else [x] if x else []

def era_of(y):
    for e in d['eras']:
        n = [int(x) for x in re.findall(r'\d+', e['dates'])]
        if len(n) == 1: n.append(3000)
        if n[0] <= y <= n[1]: return e['num']
    return 1 if y < 312 else 10

rows, texts = [], {}
def add(key, kind, era, title, text, sources, std, rec, extra=''):
    s = grade_profile_text(text)
    texts[key] = (kind, era, title, text, sources, std, extra)
    b = key.split('#')[0]
    rows.append(dict(key=key, kind=kind, era=era, title=title, standard=std, words=len(text.split()),
        grade=round(s.fk_names_out, 1) if s else '', ease=round(s.fre_names_out, 1) if s else '',
        over_limit=bool(s and (s.fk_names_out > 10 or s.fre_names_out < 60)),
        sources=len(sources), recorded=rec, last_audit=max(LAST.get(b, {''})), note=extra))

for e in d['eras']:
    if e.get('longDescription'):
        add('era-%d' % e['num'], 'era', e['num'], e['title'], e['longDescription'], e.get('briefSources') or [], 'Brief Kit', '')
for m in d['movements']:
    t = m.get('longDescription')
    if t:
        k = m.get('kind') or 'tradition'
        src = L(m.get('briefSources')) + L(m.get('sources')) + L((m.get('card') or {}).get('sources'))
        c = m.get('council') or {}
        src += L(c.get('sources'))
        std = 'Engine' if m.get('briefParts') else 'Brief Kit' if m['id'] in kit or m.get('briefSources') else \
            'Profile bar (Nov)' if m.get('kind') in ('person', 'major-council') else 'Original census text'
        if m['era'] == 4 and std == 'Original census text': std = 'Original, readability pass 2026-12-16'
        r = tree.get(m['id'])
        rec = 'no' if not r else 'yes' if r.get('text_sha256') == sha(t) else 'stale'
        add(m['id'], k, m['era'], m['name'], t, src, std, rec, m['status'])
    for i, s in enumerate(m.get('documentedStories') or []):
        r = doc.get('%s-%d' % (m['id'], i))
        rec = 'no' if not r else 'yes' if r.get('hash') == sha(s['text'])[:16] else 'stale'
        std = 'Engine' if s.get('briefSources') or s.get('quotationOriginals') else 'Original census text'
        add('%s#%d' % (m['id'], i), 'documented story', m['era'], s['title'], s['text'], s.get('sources') or [], std, rec,
            'tier %s; %s' % (s['tier'], s['verification']))
for s in d['stories']:
    rec = 'yes (match not checked)' if Path('cft-website/audio/stories/%s.mp3' % s['id']).exists() else 'no'
    add('map:' + s['id'], 'map story', era_of(s['year']), s['title'], s['text'], s.get('sources') or [], 'Original census text', rec, s.get('confidence', ''))
with open(OUT / 'inventory.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)

R = {
 'causal': r'\b(because|so that|therefore|as a result|led to|caused|which is why|thanks to|drove|forced)\b',
 'motive_feeling': r'\b(feared|hoped|wanted|longed|believed|felt|angry|proud|ashamed|eager|reluctant\w*|determined|convinced|jealous\w*|ambiti\w+|furious|dread\w*|grief|despair\w*)\b',
 'superlative': r'\b(most|greatest|largest|biggest|oldest|earliest|best[- ]known|longest|worst|highest|deadliest|richest|poorest|unique|unparalleled|unprecedented|rare(?:st)?|every|never|always|entire)\b',
 'first_only': r'\b(first|only|sole|last)\b',
 'accusation': r'\b(murder\w*|massacre\w*|tortur\w*|abus\w*|corrupt\w*|brib\w*|fraud|assassin\w*|rape\w*|adulter\w*|kill\w*|burn(?:ed|t)|execut\w*|coerc\w*|persecut\w*)\b',
 'sensitive': r'\b(Jew\w*|Muslim\w*|Islam\w*|slave\w*|enslav\w*|women|coloni\w*|heres\w*|heretic\w*|conquest|pogrom|caliph\w*|crusad\w*|Indigenous|mission school|residential|Nazi\w*|apartheid|genocide)\b',
 'numbers': r'\b(\d{1,3}(?:,\d{3})+|\w+ (?:thousand|million)|hundreds|thousands)\b',
 'modern_voice': r'\b(historians?|scholars?|scholarship|modern (?:research|study|writer)\w*|recent work)\b',
}
WEAK = r'snippet|not consulted|only through|summary|secondhand|second-hand|not opened|not read|could not|unverified|not verified|abstract|reference summar'
sc = []
for k, (kind, era, title, text, src, std, extra) in texts.items():
    blob = json.dumps(src, ensure_ascii=False)
    row = dict(key=k, kind=kind, era=era, title=title, standard=std)
    row.update({n: len(re.findall(p, text, re.I)) for n, p in R.items()})
    row['no_sources'] = int(not src)
    row['no_file_link'] = int(not re.search(r'cic/texts|"file"', blob))
    row['weak_source_words'] = len(re.findall(WEAK, blob + extra, re.I))
    row['older_than_kit'] = int(std.startswith(('Original', 'Profile')))
    row['score'] = min(row['causal'], 4) + 2 * min(row['motive_feeling'], 4) + min(row['superlative'], 4) + min(row['first_only'], 3) \
        + 2 * min(row['accusation'], 3) + 2 * min(row['sensitive'], 4) + min(row['numbers'], 3) + 3 * row['no_sources'] \
        + 2 * row['weak_source_words'] + 2 * row['older_than_kit']
    sc.append(row)
sc.sort(key=lambda r: -r['score'])
with open(OUT / 'screening.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, sc[0].keys()); w.writeheader(); w.writerows(sc)
from collections import Counter
print(len(rows), Counter(r['kind'] for r in rows)); print(sorted(Counter((r['era'], r['kind']) for r in rows).items()))
print(Counter(r['standard'] for r in rows)); print(Counter(r['recorded'] for r in rows))
print(Counter(r['note'].split('; ', 1)[-1] for r in rows if r['kind'] == 'documented story').most_common(12))
print('no sources', Counter((r['kind'], r['era']) for r in rows if not r['sources']))
for e in range(1, 11):
    print(e); [print('   ', r['score'], r['key'], '|', r['title'], '| weak', r['weak_source_words']) for r in sc if r['era'] == e][:0]
    for r in [r for r in sc if r['era'] == e][:9]: print('   ', r['score'], r['kind'], r['key'], '|', r['title'], '| weak', r['weak_source_words'])
