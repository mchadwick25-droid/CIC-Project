"""Screen W1a worlds' claim records for risk signals. Output: screening.csv. Candidates only, not findings.
Run from the repo root: python3 <this file>"""
import csv, glob, os, re, yaml
HOLD = {'syr.term.qyama', 'alx.dw.original-sin', 'alx.dw.empire'}
WORLDS = ['alx', 'cappadocian', 'desert', 'syr']
FIELDS = {
 'doctrinal_witness': ['text', 'positions'], 'contested_claim': ['claim', 'held_against', 'concedes'],
 'honest_limit': ['statement'], 'story': ['tellable_as', 'telling', 'telling_short', 'telling_medium', 'telling_long', 'heart'],
 'term': ['plain_meaning', 'quick_meaning', 'senses'], 'gravity': ['name', 'description'], 'force': ['name', 'description'],
 'figure': ['bridge_line'], 'world_core': ['horizon', 'formation_logic', 'thinness', 'cautions', 'living_traditions'],
 'demonstration': ['exchange'],
}
SENS = r'\b(jews?|jewish|synagogue|wom[ae]n|virgins?|wife|wives|slaves?|enslaved|kill\w*|violen\w*|burn\w*|rich|wealth|poor|suffer\w*|hell|saved|salvation|suicide|heretic\w*|pagan\w*)\b'
ABS = r'\b(all|every|everyone|always|never|none|nobody|no one|only|nothing|not one)\b'
CAUSE = r'\b(because|therefore|so that|caused|led to|which is why|that is why|as a result|in order to)\b'
ABSENCE = r'(no (text|record|source|word|account)|we do not (hold|have|know)|nothing (survives|we)|not (one|a single)|does not survive|survives? no|nowhere)'
def flat(v):
    if isinstance(v, str): return v
    if isinstance(v, list): return ' '.join(flat(x) for x in v)
    if isinstance(v, dict): return ' '.join(flat(x) for x in v.values())
    return ''
rows = []
for w in WORLDS:
    win = yaml.safe_load(open(f'records/worlds/{w}.yaml'))['time_window']
    for t, fs in FIELDS.items():
        for p in sorted(glob.glob(f'records/{w}/{t}/*.md')):
            r = yaml.safe_load(open(p, encoding='utf-8').read().split('---\n', 2)[1])
            if r['id'] in HOLD: continue
            c = r['confidence']; src = r.get('sources') or []
            tx = ' '.join(flat(r.get(f)) for f in fs)
            n = lambda pat: len(re.findall(pat, tx, re.I))
            loci = [str(s.get('locus') or '') for s in src]
            noline = sum(1 for l in loci if not re.search(r'\blines?\b|:\d', l, re.I))
            thin = c['formation_confidence'] in ('Documented', 'Widely Accepted') and (not src or noline == len(src))
            yrs = [int(y) for y in re.findall(r'\b([1-9]\d{2,3})\b(?! (?:lines|years))', tx)]
            out = sorted({y for y in yrs if 100 <= y <= 2100 and not win['start'] <= y <= win['end']})
            s = dict(collective_we=n(r'\b(we|our|us)\b'), absolutes=n(ABS), causal=n(CAUSE), absence=n(ABSENCE), sensitive=n(SENS))
            score = min(s['absolutes'], 5) + 2*min(s['causal'], 3) + 2*min(s['absence'], 3) + min(s['sensitive'], 5) + (3 if thin else 0) \
                + (3 if c['verification_state'] == 'verified-via-authority' else 0) + (2 if c['verification_state'] == 'named-not-rechecked' else 0) \
                + (1 if len(src) == 1 else 0) + (2 if out else 0) + {'world_core': 6, 'doctrinal_witness': 4, 'demonstration': 4, 'story': 3, 'honest_limit': 3}.get(t, 0)
            rows.append(dict(world=w, record_id=r['id'], record_type=t, score=score, formation_confidence=c['formation_confidence'],
                verification_state=c['verification_state'], n_sources=len(src), sources_without_line=noline, thin_for_confidence=int(thin),
                out_of_window_years=' '.join(map(str, out)), **s, status='screened'))
rows.sort(key=lambda r: -r['score'])
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'screening.csv')
with open(out, 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
print(len(rows), {w: sum(r['world'] == w for r in rows) for w in WORLDS})
