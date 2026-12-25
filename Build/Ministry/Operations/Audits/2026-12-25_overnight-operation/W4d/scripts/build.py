"""Builds findings.jsonl, examined-correct.jsonl, tally.csv, status.csv, not-checkable.csv, Corrections.md, rates.json and progress.json
from batches/b*.py. Run from the repo root. Each batch calls F (finding), C (examined, correct in the parts checked), T (tally)."""
import json, csv, re, glob, collections, datetime, sys
W = 'Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4d/'
d = json.load(open('cic-website/data/world-census.json')); MS = {m['id']: m for m in d['movements']}
FN, CO, TA, ERR = [], [], {}, []
FIELDS = ('longDescription', 'teaser', 'shortDescription', 'why', 'relationsSummary', 'legacy')
def F(item, claim, problem, dtype, sev, src, lines, passage, new, conf='Documented', unc='', sup='', conf_ev='', rep='', status='candidate_prepared', dep=''):
    m = MS[item]
    if not any(claim in str(m.get(f) or '') for f in FIELDS): ERR.append(f'claim not found verbatim: {item}: {claim[:70]}')
    for r in re.findall(r'“([^”]+)” Write', rep):
        if not any(r in str(m.get(f) or '') for f in FIELDS): ERR.append(f'repeat not verbatim: {item}: {r[:70]}')
    for one in src.split('; '):
        if one:
            try: open('cic/texts/' + one)
            except OSError: ERR.append(f'no such source: {one}')
    where = next((f for f in FIELDS if claim in str(m.get(f) or '')), '')
    FN.append(dict(id='', world='church-family-tree', era=m['era'], item=item, field=where, original_claim=claim, problem=problem, defect_type=dtype, severity=sev,
        source_file='; '.join('cic/texts/' + s for s in src.split('; ') if s), source_lines=lines, source_passage=passage, supporting_evidence=sup, conflicting_evidence=conf_ev,
        proposed_wording=new, confidence=conf, remaining_uncertainty=unc, dependencies=dep, known_or_new='new', status=status, candidate_file='', repeated_in=rep))
def C(item, claims, src, lines, note='', status='source_verified'):
    assert item in MS, item
    for one in src.split('; '):
        if one:
            try: open('cic/texts/' + one)
            except OSError: ERR.append(f'no such source: {one}')
    CO.append(dict(item=item, era=MS[item]['era'], claims_checked=claims, source_file='; '.join('cic/texts/' + s for s in src.split('; ') if s), source_lines=lines, status=status, note=note))
def sentences(t): return len([s for s in re.split(r'(?<=[.!?])[\'"”’)]*\s+(?=[A-Z‘“\'"(])', t or '') if s.strip()])
def T(item, checked, group, note='', needs=''):
    assert item in MS, item; assert item not in TA, item
    n = sentences(MS[item].get('longDescription')); TA[item] = dict(item=item, era=MS[item]['era'], group=group, sentences=n, checked=min(checked, n), needs_source=needs, note=note)
for f in sorted(glob.glob(W + 'batches/b*.py')): exec(open(f).read())
def rep_ok(m, r): return any(r in str(v) for v in m.values()) or any(r in str(q) for q in (m.get('voices') or []))
for x in FN:
    for r in re.findall(r'“([^”]+)” Write', x['repeated_in']):
        if not rep_ok(MS[x['item']], r): ERR.append(f"repeat not verbatim: {x['item']}: {r[:70]}")
    for one in x['source_file'].split('; '):
        if one:
            try: open(one)
            except OSError: ERR.append(f'no such source: {one}')
rank = {'blocking': 0, 'major': 1, 'minor': 2}
for i, x in enumerate(FN, 1): x['id'] = f'W4d-{i:03d}'
by = collections.defaultdict(list)
for x in FN: by[x['item']].append(x)
for k in by:
    if k not in TA: ERR.append('finding without tally: ' + k)
for x in CO:
    if x['item'] not in TA: ERR.append('correct item without tally: ' + x['item'])
def dump(p, rows): open(W + p, 'w').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
dump('findings.jsonl', FN); dump('examined-correct.jsonl', CO)
VER = {c['item'] for c in CO if c['status'] == 'source_verified'}
rows = []
for k, t in sorted(TA.items(), key=lambda kv: (kv[1]['era'], kv[0])):
    fs = by.get(k, []); worst = min((x['severity'] for x in fs), key=rank.get, default='')
    rated = 'yes' if t['checked'] >= 1 and (fs or k in VER) else 'no'
    rows.append({**t, 'rated': rated, 'worst': worst, 'findings': ' '.join(x['id'][4:] for x in fs)})
with open(W + 'tally.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, ['item', 'era', 'group', 'sentences', 'checked', 'rated', 'worst', 'findings', 'needs_source', 'note'], extrasaction='ignore'); w.writeheader(); w.writerows(rows)
def wilson(k, n):
    if not n: return None
    z = 1.96; p = k / n; c = p + z*z/(2*n); h = z * ((p*(1-p) + z*z/(4*n)) / n) ** .5; q = 1 + z*z/n
    return [round(100*(c-h)/q), round(100*(c+h)/q)]
def rate(rs):
    r = [x for x in rs if x['rated'] == 'yes']; a = sum(1 for x in r if x['worst']); s = sum(1 for x in r if x['worst'] in ('blocking', 'major'))
    n = len(r)
    return dict(examined=len(rs), rated=n, any_fault=a, any_pct=round(100*a/n) if n else None, any_range=wilson(a, n), serious=s, serious_pct=round(100*s/n) if n else None, serious_range=wilson(s, n),
        sentences=sum(x['sentences'] for x in r), checked=sum(x['checked'] for x in r))
R = dict(all=rate(rows), by_era={e: rate([x for x in rows if x['era'] == e]) for e in range(1, 11)}, by_group={g: rate([x for x in rows if x['group'] == g]) for g in sorted({x['group'] for x in rows})},
    severity=collections.Counter(x['severity'] for x in FN), finding_status=collections.Counter(x['status'] for x in FN))
json.dump(R, open(W + 'rates.json', 'w'), indent=1)
o = ['# Corrections proposed by W4d', '', 'Proposed work for Mark’s review. Nothing live was changed. Every entry gives the exact words on the page now and the words to put in their place. “Examined” means the correction rests on general knowledge, or on the text itself, and needs a source before release. One independent reviewer checked findings 001 to 041; both grades are shown. Wordings changed after that review have not been checked again.', '']
for sev in ('blocking', 'major', 'minor'):
    xs = [x for x in FN if x['severity'] == sev]
    if not xs: continue
    o += [f'## {sev.capitalize()} ({len(xs)})', '']
    for x in xs:
        o += [f"### {x['id']} · era {x['era']} · {MS[x['item']]['name']} (`{x['item']}`, {x['field']})", '', f"- **Now:** {x['original_claim']}", f"- **Fault:** {x['problem']}", f"- **Write:** {x['proposed_wording']}"]
        if x['first_wording']: o.append(f"- **Not to be used as written:** my first wording, “{x['first_wording']}”. The review found that it would add a new error. Use the wording above.")
        o.append(f"- **Severity:** worker {x['worker_severity']}, reviewer {x['reviewer_severity']}")
        if x['repeated_in']: o.append(f"- **Same fault elsewhere:** {x['repeated_in']}")
        o.append('- **Source:** ' + (f"`{x['source_file']}`, {x['source_lines']}: “{x['source_passage']}”" if x['source_file'] else f"online, {x['source_url']}, {x['source_lines']}: “{x['source_passage']}”" if x['source_url'] else 'none opened') + f" ({x['confidence']}; {x['status']})")
        if x['remaining_uncertainty']: o.append(f"- **Still open:** {x['remaining_uncertainty']}")
        o.append('')
open(W + 'Corrections.md', 'w').write('\n'.join(o))
json.dump(dict(workstream='W4d', updated_utc=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), done=[r['item'] for r in rows], in_progress=[], remaining='see SUMMARY.md', blockers=[],
    counts=dict(collections.Counter(x['status'] for x in FN) + collections.Counter(x['status'] for x in CO)), paths=['SUMMARY.md', 'Corrections.md', 'findings.jsonl', 'examined-correct.jsonl', 'tally.csv', 'rates.json', 'batches/', 'scripts/']), open(W + 'progress.json', 'w'), indent=1)
print(json.dumps(R['all'])); print(dict(R['severity'])); print('\n'.join(ERR) or 'no errors')
