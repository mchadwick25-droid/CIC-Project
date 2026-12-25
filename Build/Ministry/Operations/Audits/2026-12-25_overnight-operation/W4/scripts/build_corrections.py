"""corrections/Corrections.md: every finding with the words now live, the words proposed, and the source."""
import json, csv
from pathlib import Path
W = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4')
F = [json.loads(l) for l in open(W / 'findings.jsonl')]
inv = {r['key']: r for r in csv.DictReader(open(W / 'inventory.csv'))}
o = ['# Proposed corrections, Church Family Tree', '', 'Proposed for Mark’s review. Nothing here is approved, and no live text was changed. Under `Engine/steps/changes.md` Mark rules on each fault before a hand touches the text. Where a full draft exists, use the draft instead of the single sentences.', '']
order = {'blocking': 0, 'major': 1, 'minor': 2}
for era in range(1, 11):
    rows = sorted([f for f in F if f['era'] == era], key=lambda f: (order[f['severity']], f['item']))
    if not rows: continue
    o += ['## Era %d' % era, '']
    for f in rows:
        o += ['### %s, %s: %s' % (f['id'], f['severity'], inv[f['item']]['title']), '', '`%s`. %s' % (f['item'], f['problem']), '',
              '- **Now:** ' + f['original_claim'], '- **Proposed:** ' + f['proposed_wording'],
              '- **Source:** ' + (('`%s`, lines %s. “%s”' % (f['source_file'], f['source_lines'], f['source_passage'])) if f['source_file'] else 'none opened'),
              '- **New recording:** ' + f['needs_new_recording'] + (('. **Draft:** `%s`' % f['candidate_file']) if f['candidate_file'] else '')]
        if f.get('repeated_in'): o.append('- **Also change:** ' + f['repeated_in'])
        if f['remaining_uncertainty']: o.append('- **Still uncertain:** ' + f['remaining_uncertainty'])
        o.append('')
(W / 'corrections').mkdir(exist_ok=True)
(W / 'corrections/Corrections.md').write_text('\n'.join(o))
