"""Build complete candidate records from tools/specs_<world>.py. Each spec names only the changed keys;
everything else is copied from records/. Status becomes draft and the use note provisional.
Run from the repo root: python3 <this file>"""
import importlib.util, glob, os, re, sys, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from guards import GUARDS; OUT = os.path.join(os.path.dirname(HERE), 'candidates')

HOLD = {'syr.demo.someone-like-me', 'syr.dw.failures'}  # wait for the date of the Teaching of the Apostles
class D(yaml.SafeDumper): pass
def _s(d, v):
    return d.represent_scalar('tag:yaml.org,2002:str', v, style='|' if '\n' in v and not v.endswith(' ') else None)
D.add_representer(str, _s)
def dump(k, v): return yaml.dump({k: v}, Dumper=D, allow_unicode=True, sort_keys=False, width=100)

def setkey(fm, key, value):
    block = dump(key, value).rstrip('\n')
    pat = re.compile(rf'^{re.escape(key)}:.*?(?=^[A-Za-z_]+:|\Z)', re.S | re.M)
    if pat.search(fm): return pat.sub(lambda m: block + '\n', fm, count=1)
    return fm.rstrip('\n') + '\n' + block + '\n'

def build(world, rid, spec):
    if 'new' in spec:
        rtype = spec['new']['record_type']; fm = ''.join(dump(k, v) for k, v in spec['new'].items()); body = spec.get('body', '')
    else:
        p = [x for x in glob.glob(f'records/{world}/*/{rid}.md')][0]
        _, fm, body = open(p, encoding='utf-8').read().split('---\n', 2)
        rec = yaml.safe_load(fm); rtype = rec['record_type']
        for a, b in spec.get('sub', []):  # (field, old, new) edits on the parsed value
            pass
        for field, pairs in spec.get('edit', {}).items():
            v = rec[field]
            def walk(x, old, new, hit):
                if isinstance(x, str):
                    if old in x: hit[0] += 1; return x.replace(old, new)
                    return x
                if isinstance(x, list): return [walk(i, old, new, hit) for i in x]
                if isinstance(x, dict): return {k: walk(i, old, new, hit) for k, i in x.items()}
                return x
            for old, new in pairs:
                hit = [0]; v = walk(v, old, new, hit)
                assert hit[0] == 1, (rid, field, hit[0], old[:60])
            fm = setkey(fm, field, v)
        for k, v in spec.get('set', {}).items(): fm = setkey(fm, k, v)
        if 'add_sources' in spec:
            fm = setkey(fm, 'sources', (yaml.safe_load(fm).get('sources') or []) + spec['add_sources'])
        if 'conf' in spec: fm = setkey(fm, 'confidence', {**rec['confidence'], **spec['conf']})
        if rec.get('use_note'):
            note = {**rec['use_note'], **spec.get('note', {}), 'status': 'provisional'}; nf = list(note.get('not_for') or [])
            for g in GUARDS.get(rid, []):
                if isinstance(g, tuple): assert nf.count(g[0]) == 1, (rid, g[0]); nf[nf.index(g[0])] = g[1]
                else: nf.append(g)
            assert len(nf) <= 4, (rid, len(nf)); note['not_for'] = nf; fm = setkey(fm, 'use_note', note)
        fm = setkey(fm, 'status', 'draft')
        if 'body' in spec: body = spec['body']
    yaml.safe_load(fm)
    d = os.path.join(os.path.dirname(OUT), 'on-hold') if rid in HOLD else os.path.join(OUT, world); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, rid + '.md'), 'w', encoding='utf-8').write('---\n' + fm.rstrip('\n') + '\n---\n' + body)

n = 0
for p in sorted(glob.glob(os.path.join(HERE, 'specs_*.py'))):
    s = importlib.util.spec_from_file_location('s', p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    for rid, spec in m.SPECS.items(): build(m.WORLD, rid, spec); n += 1
print(n, 'candidates built')
