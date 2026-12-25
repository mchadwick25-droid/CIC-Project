# Findings already in the feature's gap log (Church-Family-Tree/Open-Gaps.md).
for x in FN:
    if x['item'] == 'the-1904-07-revival-family-wales-mukti-india-pyo' and x['severity'] == 'major':
        x['known_or_new'] = 'known'
        x['remaining_uncertainty'] = (x['remaining_uncertainty'] + ' Already logged: “The 1904-07 revival entry calls the three revivals ‘unconnected’” (2026-11-10), waiting for the entry’s owner.').strip()
    if x['item'] == 'kongo-christianity-after-1650' and x['severity'] == 'blocking':
        x['supporting_evidence'] = (x['supporting_evidence'] + ' The gap log says that Cavazzi’s passage on Njinga’s return was not found in the scan; these lines are that passage.').strip()
