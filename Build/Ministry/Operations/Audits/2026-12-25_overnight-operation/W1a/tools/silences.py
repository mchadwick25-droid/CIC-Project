"""List sentences that claim an absence, in every screened record without a finding. Candidate text is used where one exists.
usage: silences.py [world]   (run from the repo root)"""
import glob, os, re, sys, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coverage as c
PAT = re.compile(r"\b(nothing (we|of|in|any|is|was)|we have no\b|we hold no\b|no (text|one|account|word|record|writing|other (writer|witness|teller|source)|passage|document|saying|story|letter|trace)\b|not (recorded|told|written|said|kept|preserved|attested|known|given)|never (written|recorded|told|says|said|tell|wrote)|nowhere|silent|silence|does not (say|tell|record|name|give|describe)|do(es)? not know|cannot (say|tell|show|know)|is lost|unknown|not addressed|none of)", re.I)
SKIP = {'sources', 'relations', 'confidence', 'use_note', 'retrieval', 'reading_card', 'modern_contrast', 'why_sources_cannot_answer', 'id', 'canon_cells'}
def flat(v, k=''):
    if isinstance(v, dict):
        for a, b in v.items():
            if a not in SKIP: yield from flat(b, a)
    elif isinstance(v, list):
        for x in v: yield from flat(x, k)
    elif isinstance(v, str): yield k, v
for r, x in c.rows.items():
    if (len(sys.argv) > 1 and x['world'] != sys.argv[1]) or c.st.get(r) == 'faulty': continue
    p = glob.glob(f"records/{x['world']}/*/{r}.md")[0]
    seen = set()
    for k, v in flat(yaml.safe_load(open(p, encoding='utf-8').read().split('---\n', 2)[1])):
        for s in re.split(r'(?<=[.!?])\s+', re.sub(r'\s+', ' ', v)):
            if PAT.search(s) and s not in seen: seen.add(s); print(f"{r.split('.', 1)[1]} [{k}] {s[:260]}")
