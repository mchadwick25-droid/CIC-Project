"""Write progress.json. args: in_progress text, remaining text (split by |)"""
import collections, csv, datetime, json, sys
from pathlib import Path
O = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4b')
R = list(csv.DictReader(open(O / 'primary-text-match.csv')))
WORD = {'correct': 'source_verified', 'faulty': 'candidate_prepared', 'partial': 'source_verified', 'w4': 'candidate_prepared'}
c = collections.Counter(WORD.get(r['verdict'], 'not_examined') for r in R)
s = collections.Counter(json.loads(l)['severity'] for l in open(O / 'findings.jsonl'))
eras = {e: dict(collections.Counter((r['match'] or 'open') + ('/' + r['verdict'] if r['verdict'] else '') for r in R if r['era'] == str(e))) for e in range(1, 6)}
json.dump(dict(workstream='W4b', updated_utc=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), done=eras,
    in_progress=[x for x in sys.argv[1].split('|') if x], remaining=[x for x in sys.argv[2].split('|') if x], blockers=[], counts=dict(c), findings=dict(s),
    paths=dict(match='primary-text-match.csv', findings='findings.jsonl', correct='examined-correct.jsonl', corrections='corrections/Corrections.md', summary='SUMMARY.md')),
    open(O / 'progress.json', 'w'), indent=1, ensure_ascii=False)
