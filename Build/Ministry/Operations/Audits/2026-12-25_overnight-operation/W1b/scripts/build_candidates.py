"""Write candidate records: exact text replacements over the current records, status set to draft."""
import re, sys, yaml, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[7]
OUT = pathlib.Path(__file__).resolve().parents[1] / 'candidates'
DQ = lambda s: s.replace("'", "''")
def rx(old): return r'\s+'.join(re.escape(w) for w in old.split())
def src(sid, locus): return "- source_id: %s\n  locus: '%s'\n  license: public-domain\n" % (sid, DQ(locus))
C = {}
def rec(path, *subs, sources=(), note=None): C[path] = (subs, sources, note)
A='cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml'; L='cic/texts/npnf101_augustine-confessions-letters.xml'
D='cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml'; G='cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml'
PL43='cic/texts/augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt'
exec((pathlib.Path(__file__).parent / 'candidate_edits.py').read_text(encoding='utf-8'))
bad = 0
for path, (subs, sources, note) in C.items():
    t = (ROOT/'records'/path).read_text(encoding='utf-8')
    head, body = t[4:].split('\n---', 1)
    for old, new in subs:
        m = list(re.finditer(rx(old), head))
        if len(m) != 1: print('NOMATCH', len(m), path, old[:70]); bad += 1; continue
        head = head[:m[0].start()] + new + head[m[0].end():]
    head = head.replace('\nstatus: ready', '\nstatus: draft', 1)
    head = head.replace('\n  status: reviewed', '\n  status: provisional', 1)
    if sources:
        head = head.replace('\nsources: []', '\nsources:', 1)
        ind = head.index('\nsources:') + len('\nsources:')
        head = head[:ind] + '\n' + ''.join(src(*s) for s in sources).rstrip('\n') + head[ind:]
    try: d = yaml.safe_load(head)
    except yaml.YAMLError as e: print('YAML', path, str(e)[:300]); bad += 1; continue
    assert d['status'] == 'draft', path
    w, name = path.split('/')[0], path.split('/')[-1]
    dest = (OUT.parent/'held-for-mark'/w) if path in HELD else OUT/w
    dest.mkdir(parents=True, exist_ok=True)
    for old, new in BODY.get(path, ()):
        m = list(re.finditer(rx(old), body))
        if len(m) != 1: print('NOMATCH body', path, old[:60]); bad += 1; continue
        body = body[:m[0].start()] + new + body[m[0].end():]
    body = body.lstrip('\n').rstrip('\n') + ('\n\n' + note if note else '') + '\n'
    (dest/name).write_text('---\n' + head + '\n---\n' + body, encoding='utf-8')
print(len(C), 'candidates;', bad, 'failed edits')
