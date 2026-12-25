"""Assemble findings.jsonl and examined-correct.jsonl from tools/findings_*.py, and check each entry:
original_claim must be word for word in the record, source_passage word for word in the source at the cited lines
(markup, line breaks and footnotes ignored). Run from the repo root: python3 <this file>"""
import sys, glob, importlib.util, json, os, re, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
KEYS = ['root_fault', 'hold', 'review_response', 'source_fit', 'id','world','record_id','original_claim','problem','defect_type','severity','source_file','source_lines','source_passage','supporting_evidence','conflicting_evidence','proposed_wording','confidence','remaining_uncertainty','dependencies','known_or_new','status','candidate_file']
def norm(s): return re.sub(r'[^a-z0-9]+', '', s.lower().replace('\u2019', "'"))
def flat(v):
    if isinstance(v, str): return v
    if isinstance(v, list): return ' '.join(flat(x) for x in v)
    if isinstance(v, dict): return ' '.join(flat(x) for x in v.values())
    return str(v)
def src(f, rng, notes=False):
    L = open('cic/texts/' + f, encoding='utf-8', errors='replace').read().split('\n'); out = []
    for a, b in re.findall(r'(\d+)(?:-(\d+))?', rng): out += L[int(a)-1:int(b or a)]
    s = '\n'.join(out); s = s if notes else re.sub(r'<note.*?</note>', '', s, flags=re.S); s = re.sub(r'<[^>]*>', '', s, flags=re.S)
    return re.sub(r'\[[^\]]{0,20}\]', '', s)
sys.path.insert(0, HERE); from roots import BY_NUM as ROOTS; from corrections import CORR, FIT
bad, F, C, n = [], [], [], 0
ORDER = ['syr', 'alx', 'desert', 'cappadocian', 'second', 'third']  # fixed, so ids stay stable as worlds are added
for p in [q for q in (os.path.join(HERE, f'findings_{w}.py') for w in ORDER) if os.path.exists(q)]:
    sp = importlib.util.spec_from_file_location('m', p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for e in m.FINDINGS:
        n += 1; e = {'id': f'W1a-{n:03d}', 'world': m.WORLD, **e, **CORR.get(n, {})}; e.setdefault('source_fit', FIT.get(n, '')); e.setdefault('hold', ''); e.setdefault('review_response', '')
        e.setdefault('root_fault', ROOTS.get(n, '')); e.setdefault('known_or_new', 'new'); e.setdefault('dependencies', ''); e.setdefault('conflicting_evidence', ''); e.setdefault('supporting_evidence', '')
        cf = f"candidates/{e['world']}/{e['record_id']}.md"
        if not os.path.exists(os.path.join(OUT, cf)): cf = f"on-hold/{e['record_id']}.md"
        has = os.path.exists(os.path.join(OUT, cf))
        e.setdefault('candidate_file', cf if has else ''); e.setdefault('status', 'candidate_prepared' if has else 'source_verified')
        pth = e.pop('path', None); rp = [pth] if pth else glob.glob(f"records/{e['world']}/*/{e['record_id']}.md")
        rt = norm(flat(yaml.safe_load(open(rp[0], encoding='utf-8').read() if rp[0].endswith('.yaml') else open(rp[0], encoding='utf-8').read().split('---\n', 2)[1]))) if rp else ''
        for part in e['original_claim'].split(' ... ') if rp else []:
            if norm(part) not in rt: bad.append((e['id'], 'claim', part[:70]))
        if e['source_file']:
            st = norm(src(e['source_file'], e['source_lines'])) + '|' + norm(src(e['source_file'], e['source_lines'], notes=True))
            for part in e['source_passage'].split(' ... '):
                if norm(part) not in st: bad.append((e['id'], 'passage', part[:70]))
        F.append({k: e.get(k, '') for k in KEYS})
    C += [{'world': m.WORLD, **c} for c in m.CORRECT]
for name, rows in (('findings.jsonl', F), ('examined-correct.jsonl', C)):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(len(F), 'findings', len(C), 'correct;', 'check failures:', bad)
