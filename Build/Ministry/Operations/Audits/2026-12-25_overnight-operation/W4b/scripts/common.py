"""Shared store for the W4b batches. F = finding, C = examined and correct, N = not held or uncertain."""
FIND, OK, MATCH, AMEND = [], [], {}, {}
T = 'cic/texts/'
def F(item, sev, typ, claim, problem, file, lines, passage, proposed, unc='', sup='', con='', conf='Documented', known='new'):
    FIND.append(dict(item=item, severity=sev, defect_type=typ, original_claim=claim, problem=problem, source_file=T + file,
        source_lines=lines, source_passage=passage, proposed_wording=proposed, remaining_uncertainty=unc,
        supporting_evidence=sup, conflicting_evidence=con, confidence=conf, known_or_new=known))
def C(item, claims, file, lines, note=''):
    OK.append(dict(item=item, claims_checked=claims, source_file=T + file, source_lines=lines, note=note))
def M(item, status, file='', work='', note='', verdict=''):
    """status held | not_held | uncertain; verdict correct | faulty | partial | '' (held, not yet read)"""
    MATCH[item] = dict(match=status, file=file, work=work, note=note, verdict=verdict)
