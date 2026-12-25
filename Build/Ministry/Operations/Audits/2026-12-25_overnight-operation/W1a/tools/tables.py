"""Print the fault-rate table and the root-fault list for SUMMARY.md. Run from the repo root."""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coverage as c
W = ['alx', 'cappadocian', 'desert', 'syr']; F = [x for x in c.F if x['status'] != 'withdrawn']; tot = collections.Counter()
first = {f['record_id'] for f in c.F if int(f['id'][4:]) <= 77} | {x['item'].split(' ')[0] for x in c.C}
print('| World | Claim records | Source opened | Correct | Faulty | Not checkable here | Root faults | Fault rate, second pass |\n|---|---|---|---|---|---|---|---|')
for w in W + ['all']:
    rs = [r for r in c.rows if w in (c.rows[r]['world'], 'all')]; n = collections.Counter(c.st[r] for r in rs)
    late = collections.Counter(c.st[r] for r in rs if r not in first); roots = {f['root_fault'] for f in F if w in (f['world'], 'all')}
    a, b = late['faulty'], late['faulty'] + late['correct']
    print(f"| {w} | {len(rs)} | {n['correct'] + n['faulty']} | {n['correct']} | {n['faulty']} | {n['uncheckable']} | {len(roots)} | {a} of {b} ({round(100 * a / b)}%) |")
if len(sys.argv) > 1:
    by = collections.OrderedDict()
    for f in F: by.setdefault(f['root_fault'], []).append(f)
    for k, v in by.items():
        if len(v) > 1: print(f"- {k}: " + ', '.join(f"{x['id'][4:]} {x['record_id'].split(' (')[0]}" for x in v))
sev = {f['record_id'] for f in F if f['severity'] in ('blocking', 'major')}
for w in W + ['all']:
    p = [r for r in c.rows if w in (c.rows[r]['world'], 'all') and r not in first and c.st[r] in ('correct', 'faulty')]; k = sum(r in sev and c.st[r] == 'faulty' for r in p)
    print(f'serious {w}: {k} of {len(p)} ({round(100 * k / len(p))}%)')
print(collections.Counter(f['severity'] for f in F), len({f['root_fault'] for f in F}), sum('absence' in f['defect_type'] or 'silence' in f['defect_type'] for f in F))
