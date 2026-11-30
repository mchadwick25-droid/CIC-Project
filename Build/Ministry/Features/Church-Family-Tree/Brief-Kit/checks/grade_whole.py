"""Grade on the whole text: every finding the brief review upheld, and the final check's,
weighed by its size (Stage Two Kit, section 5; Brief Kit, Part 3, step 6).

Reads a story's grade folder (its scans, listener read and hedged dates) through grade.py beside
this file. A held scan finding or a listener finding is scored only where the brief review upheld
it in its Review_Rulings.json; one the review did not uphold is not scored, and one it did not rule
on stops the run. The final check's Final_Check_Findings.json adds its findings on the changed
sentences. For each story id, each file is looked for at <folder>/reviews/<id>_<name>, then in the
story folder: the grade folder's parent when it is named for the id, or <parent>/<id>/. Each
finding carries its bar number (Brief Kit, Part 3): the one its read gave, or else the bar line its
kind of finding names. Run from the repository root:
python Build/Ministry/Features/Church-Family-Tree/Brief-Kit/checks/grade_whole.py <folder> [--calibrate <folder>] [--before-rulings | --no-final-check]
Writes Grade_Whole.json and Grades_Whole.csv in the folder. Where the folder holds grade.py's
Grades.json, each row carries that grade beside its own. --calibrate scores a second grade folder
the same way and writes Calibration_Whole.json beside the first. --before-rulings scores every held
finding, for a grade folder made before the brief review ruled on the readers' findings.
--no-final-check scores the upheld findings of a text that had no final check (a Kit 3 brief), for
comparison with Brief Kit scores; it writes Grade_Whole_No_Final_Check.json and its .csv instead.
"""
import csv
import importlib.util
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- Weights by size, committed before any brief was scored. ----
SIZE = {
    'note': 0,    # Shown, not counted: the listener's drift line, where attention wanders.
    'small': 1,   # One clause fixes it, and the listener is not misled meanwhile.
    'medium': 3,  # A claim the listener takes as the record that the record does not hold, or a lost thread.
    'large': 6,   # A misread source, a missing heart, a softened record, or a story the listener leaves.
}

# Each finding kind the method already has, and its size.
KIND = {
    ('rigor', 'bare', 'Passing'): ('small', 'a thing or act left unexplained on the way; one clause supplies it'),
    ('rigor', 'bare', 'Supporting'): ('small', 'unexplained where the story leans on it, still one clause to supply'),
    ('rigor', 'bare', 'Central'): ('large', 'the heart itself left unexplained: missing essential material'),
    ('rigor', 'hedged date', 'any'): ('small', 'a date hedged but resting on modern reckoning; Mark ruled it one modern finding, and Moses the Black B'),
    ('rigor', 'modern', 'Passing'): ('small', 'an unnamed modern view in a side clause; cut or attribute it'),
    ('rigor', 'modern', 'Supporting'): ('small', 'an unnamed modern view where the story leans on it, still a clause to cut'),
    ('rigor', 'modern', 'Central'): ('large', 'the heart told through a modern view'),
    ('rigor', 'guess', 'Passing'): ('medium', 'a modern guess told as the record: the listener is misled, though one clause cuts it'),
    ('rigor', 'guess', 'Supporting'): ('medium', 'a modern guess told as the record where the story leans on it'),
    ('rigor', 'guess', 'Central'): ('large', 'the heart rests on a modern guess told as the record'),
    ('rigor', 'trust', 'sentence'): ('medium', 'a sentence the trust read found the sources do not hold'),
    ('rigor', 'trust', 'heart'): ('large', 'a sentence on the heart that the sources do not hold'),
    ('craft', 'test line', 'any'): ('large', 'after one hearing the listener cannot say who, what, or why: the heart is missing'),
    ('craft', 'opening', 'any'): ('small', 'the opening lacks a when or where; a clause fixes it'),
    ('craft', 'bare', 'any'): ('small', 'the listener lost a thing named without its explanation; one clause'),
    ('craft', 'tell', 'any'): ('small', 'a tell Part 1 names, in one sentence; cut or retell it'),
    ('craft', 'thread', 'any'): ('medium', 'a sentence where the listener lost the thread: a failure to understand on one hearing'),
    ('craft', 'pull', 'no'): ('medium', 'the opening does not pull an adult listener in'),
    ('craft', 'leave', 'no'): ('large', 'the listener would not stay to the end'),
    ('craft', 'summary', 'any'): ('large', 'a summary, not a story: the form Part 1 requires is missing'),
    ('craft', 'short', 'any'): ('large', 'under the kind\'s length floor'),
    # The final check's findings on the changed sentences, where no kind above names their bar line.
    ('craft', 'false belief', 'any'): ('medium', 'a changed sentence after which the listener believes something false'),
    ('craft', 'line', 'any'): ('small', 'another craft line of the bar not met in a changed sentence; one exact change settles it'),
}

# Every held bare statement meets the kit's bar: the readers' rule is Part 1's "Explain it" rule,
# and each finding was held by both readers or the third read. Only a reader can set one aside as
# an ordinary act, and this run uses no reader.

# Grade from the summed weight, per 700 words of brief (the middle of this set's length).
PER = 700
# Upper bound of load for each letter; above D's bound is F.
THRESHOLDS = [
    ('A', 0),    # Nothing counted.
    ('B', 3),    # Up to about three one-clause fixes, or one misleading clause: OK to keep.
    ('C', 6),    # Several small fixes, or two misleading clauses: would benefit.
    ('D', 10),   # A large fault, or many mediums: should be redone.
]
# A large fault holds the dimension, and the overall, at D or below (the truth guard).
LARGE_CAP = 'D'
# Overall: the lower of rigor and craft (A=4 ... F=0), never their average.
POINTS = {'A': 4, 'B': 3, 'C': 2, 'D': 1, 'F': 0}
LETTER = {v: k for k, v in POINTS.items()}
ACTION = {'F': 'must be redone', 'D': 'should be redone', 'C': 'would benefit',
          'B': 'OK to keep', 'A': 'great as is'}
WEIGHT_NAME = {1: 'Passing', 2: 'Supporting', 3: 'Central'}
# ---- End of committed weights. ----


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def letter(points_sum, words, has_large):
    ld = points_sum * PER / max(words, 1)
    g = 'F'
    for lt, bound in THRESHOLDS:
        if ld <= bound:
            g = lt
            break
    if has_large and POINTS[g] > POINTS[LARGE_CAP]:
        g = LARGE_CAP
    return g, round(ld, 1)


# The bar line each kind of finding names (Brief Kit, Part 3, "The bar"), where its read gave none.
BAR = {
    ('rigor', 'bare'): 15, ('rigor', 'hedged date'): 4, ('rigor', 'later writer'): 5,
    ('rigor', 'modern'): 3, ('rigor', 'guess'): 3, ('rigor', 'trust'): 1,
    ('craft', 'test line'): 10, ('craft', 'opening'): 12, ('craft', 'bare'): 15, ('craft', 'tell'): 17,
    ('craft', 'thread'): 20, ('craft', 'pull'): 12, ('craft', 'leave'): 20, ('craft', 'summary'): 14,
    ('craft', 'false belief'): 22,
}


def bar_of(item, dim, kind):
    """The bar number a read wrote in its `bar:` field, else the one its kind names."""
    m = re.search(r'\d+', str(item.get('bar', ''))) if item else None
    if m:
        return int(m.group(0))
    if item and dim == 'rigor' and kind == 'bare' and item.get('missing') == 'source':
        return 1
    return BAR.get((dim, kind))


def finding(dim, kind, band, quote, fix, why='', bar=None, source=''):
    size, reason = KIND[(dim, kind, band)]
    return {'dim': dim, 'kind': kind, 'band': band, 'size': size, 'weight': SIZE[size],
            'quote': quote, 'fix': fix, 'reason': reason, 'why': why,
            'bar': bar if bar is not None else BAR.get((dim, kind)), 'source': source}


def scan_findings(items):
    out = []
    for i in items:
        band = WEIGHT_NAME.get(i.get('weight'), 'Passing')
        if i['test'] == 'bare statement':
            asks = i.get('asks', '')
            out.append(finding('rigor', 'bare', band, i['quote'],
                               f"Answer in a clause, from the source: {asks} If the old source gives only the act, leave it as told and the finding falls.",
                               i.get('decided_by', ''), bar_of(i, 'rigor', 'bare'), 'scan'))
        elif i.get('kind') == 'hedged date':
            out.append(finding('rigor', 'hedged date', 'any', i['quote'],
                               'Give the date only as roughly as the old sources allow, or cut it.', i.get('decided_by', ''),
                               bar_of(i, 'rigor', 'hedged date'), 'scan'))
        elif i.get('kind') == 'guess':
            out.append(finding('rigor', 'guess', band, i['quote'],
                               'Cut the clause, or give it in the voice of an old witness who says it.', i.get('decided_by', ''),
                               bar_of(i, 'rigor', 'guess'), 'scan'))
        else:
            out.append(finding('rigor', 'modern', band, i['quote'],
                               'Cut the clause, or say what the old sources themselves say.', i.get('decided_by', ''),
                               bar_of(i, 'rigor', i.get('kind') if i.get('kind') == 'later writer' else 'modern'), 'scan'))
        out[-1]['test'] = i['test']
    return out


def rigor_findings(items, trust):
    out = scan_findings(items)
    if trust and not trust.get('all_hold'):
        n = trust.get('not_holding', 0)
        heart = trust.get('heart_blocking', False)
        for k in range(n):
            band = 'heart' if (heart and k == 0) else 'sentence'
            out.append(finding('rigor', 'trust', band, f"trust read, sentence {k + 1} of {n} not holding ({trust.get('file', '')})",
                               trust.get('ruling', 'Retell the sentence from what the source holds, or cut it.'), source='trust'))
    return out


def listener_items(path):
    """The quoted lines of each listener block, by section label."""
    out = {}
    for block in re.split(r'^## ', open(path, encoding='utf-8').read(), flags=re.M)[1:]:
        pid = block.split('\n', 1)[0].strip()
        sec, cur = {}, None
        for line in block.split('\n')[1:]:
            m = re.match(r'^([A-Z][A-Za-z -]+):', line)
            if m:
                cur = m.group(1)
                sec.setdefault(cur, [])
            elif line.startswith('- ') and cur:
                q = re.match(r'- "(.*)"\s*\|\s*(.*)$', line)
                sec[cur].append((q.group(1), q.group(2)) if q else (line[2:], ''))
        out[pid] = sec
    return out


def craft_findings(r, li, words, floor):
    out = []
    lines = li or {}
    tl = lines.get('Unfilled test lines', [])
    for k in range(r['unfilled'] or 0):
        q = tl[k] if k < len(tl) else ('test line', '')
        out.append(finding('craft', 'test line', 'any', q[0], f"Give the listener this in the story: {q[1] or q[0]}"))
    if r['opening']:
        out.append(finding('craft', 'opening', 'any', r['opening_note'], 'Bring the ' + r['opening_note'].replace('missing ', '') + ' into the opening, in a clause.'))
    bl = lines.get('Bare statements', [])
    for k in range(r['bare'] or 0):
        q = bl[k] if k < len(bl) else ('bare statement', '')
        out.append(finding('craft', 'bare', 'any', q[0], f"Answer in a clause, from the source: {q[1].replace('asks: ', '')}"))
    tells = lines.get('AI tells', [])
    for k in range(r['tells'] or 0):
        q = tells[k] if k < len(tells) else ('tell', '')
        out.append(finding('craft', 'tell', 'any', q[0], f"Cut the sentence, or tell what happened instead ({q[1]})."))
    th = lines.get('Thread-losing sentences', [])
    for k in range(r['thread'] or 0):
        q = th[k] if k < len(th) else ('thread', '')
        out.append(finding('craft', 'thread', 'any', q[0], f"Retell the sentence so the listener keeps hold of it: {q[1]}"))
    if r.get('pull') is False:
        out.append(finding('craft', 'pull', 'no', r.get('pull_note', ''), 'Open on one moment from the record with someone acting.'))
    if r['listen'] is False:
        out.append(finding('craft', 'leave', 'no', r['drift'], 'Tell it as a story in order, so the listener stays.'))
    if r['form'] == 'summary':
        out.append(finding('craft', 'summary', 'any', r['form_note'], 'Retell it as a story: one opening moment, then events in order with people acting.'))
        if words < floor:
            out.append(finding('craft', 'short', 'any', f"{words} words", f"Bring it to the kind's floor of about {floor} words, or say why the record is thin."))
    for f in out:
        f['source'] = 'listener'
    return out


def pulls(path):
    out = {}
    for block in re.split(r'^## ', open(path, encoding='utf-8').read(), flags=re.M)[1:]:
        pid = block.split('\n', 1)[0].strip()
        m = re.search(r'^Pulls in:\s*(\w+)\s*\|?\s*(.*)$', block, re.M)
        out[pid] = (m.group(1).lower() == 'yes', m.group(2).strip()) if m else (None, '')
    return out


# The listener's kinds of finding a ruling names, and those that come once per text, matched on
# their kind alone when the words differ.
LISTENER_KINDS = ('test line', 'opening', 'bare', 'tell', 'thread', 'pull', 'leave', 'summary')
ONCE = ('test line', 'opening', 'pull', 'leave', 'summary')


def story_file(here, sid, name):
    """A story's own file: in the grade folder's reviews/, else in the story's folder."""
    parent = os.path.dirname(here)
    for p in (os.path.join(here, 'reviews', f'{sid}_{name}'),
              os.path.join(parent, name) if os.path.basename(parent) == sid else None,
              os.path.join(parent, sid, name)):
        if p and os.path.exists(p):
            return p
    return None


def words_of(q):
    return ' '.join(str(q).split()).strip(' "\u201c\u201d').lower()


def find_ruling(f, rulings):
    """The review's ruling on one scan or listener finding, or None where it gave none."""
    mine = [r for r in rulings if r.get('from') == f['source']]
    if f['source'] == 'listener':
        mine = [r for r in mine if r.get('kind') == f['kind']]
    elif f.get('test'):
        mine = [r for r in mine if r.get('test', f['test']) == f['test']]
    for r in mine:
        if words_of(r.get('quote', '')) == words_of(f['quote']):
            return r
    if f['source'] == 'listener' and f['kind'] in ONCE and mine:
        return mine[0]
    return None


def upheld_only(sid, findings, rulings):
    """Keep the scan and listener findings the review upheld; say which it did not rule on."""
    kept, dropped, unruled = [], [], []
    for f in findings:
        if f['source'] not in ('scan', 'listener'):
            kept.append(f)
            continue
        r = find_ruling(f, rulings)
        if r is None:
            unruled.append(f"{sid}: {f['source']} {f['kind']} \"{f['quote']}\"")
            continue
        ruling = str(r.get('ruling', '')).strip().lower()
        if ruling not in ('upheld', 'not upheld'):
            raise SystemExit(f"{sid}: a ruling must be \"upheld\" or \"not upheld\", not \"{r.get('ruling')}\"")
        f['ruling'], f['ruling_why'] = ruling, r.get('why', '')
        (kept if ruling == 'upheld' else dropped).append(f)
    return kept, dropped, unruled


def final_findings(path):
    """The final check's findings on the changed sentences: a bar line from 1 to 9 is rigor."""
    out = []
    for i in json.load(open(path, encoding='utf-8')).get('findings', []):
        bar = int(re.search(r'\d+', str(i['bar'])).group(0))
        if bar <= 9:
            dim, kind, band = 'rigor', 'trust', 'sentence'
        else:
            kind = next((k for (d, k), b in BAR.items() if d == 'craft' and b == bar and k not in ('pull', 'leave')), 'line')
            dim, band = 'craft', 'any'
        out.append(finding(dim, kind, band, i.get('quote', ''), i.get('change', ''), i.get('why', ''), bar, 'final'))
    return out


def score(mod, here, set_path, trust_path, before_rulings=False, no_final_check=False):
    tset = json.load(open(set_path, encoding='utf-8'))
    items = mod.scan_items(here)
    listen = mod.parse_listener(here)
    li, pl = {}, {}
    import glob
    for f in sorted(glob.glob(os.path.join(here, 'listener', 'L*.md'))):
        li.update(listener_items(f))
        pl.update(pulls(f))
    trust = json.load(open(trust_path, encoding='utf-8')) if os.path.exists(trust_path) else {}
    rows = []
    for e in tset:
        key = 'tree/' + e['id']
        r = dict(listen[e['id']])
        r['pull'], r['pull_note'] = pl.get(e['id'], (None, ''))
        rf = rigor_findings(items.get(key, []), trust.get(e['id']))
        cf = craft_findings(r, li.get(e['id']), e['words'], e['floor'])
        dropped = []
        if not before_rulings:
            rp = story_file(here, e['id'], 'Review_Rulings.json')
            fp = story_file(here, e['id'], 'Final_Check_Findings.json')
            need = (('Review_Rulings.json', rp),) if no_final_check else (('Review_Rulings.json', rp), ('Final_Check_Findings.json', fp))
            if any(p is None for _, p in need):
                raise SystemExit(f"{e['id']}: no " + ' and no '.join(n for n, p in need if p is None))
            rulings = json.load(open(rp, encoding='utf-8')).get('rulings', [])
            rf, rd, ru = upheld_only(e['id'], rf, rulings)
            cf, cd, cu = upheld_only(e['id'], cf, rulings)
            if ru or cu:
                raise SystemExit('the brief review did not rule on:\n  ' + '\n  '.join(ru + cu))
            dropped = rd + cd
            for f in ([] if no_final_check else final_findings(fp)):
                (rf if f['dim'] == 'rigor' else cf).append(f)
        rl = any(f['size'] == 'large' for f in rf)
        cl = any(f['size'] == 'large' for f in cf)
        rg, rload = letter(sum(f['weight'] for f in rf), e['words'], rl)
        cg, cload = letter(sum(f['weight'] for f in cf), e['words'], cl)
        ov = LETTER[min(POINTS[rg], POINTS[cg])]
        if (rl or cl) and POINTS[ov] > POINTS[LARGE_CAP]:
            ov = LARGE_CAP
        rows.append({'id': e['id'], 'name': e['name'], 'kind': e['kind'], 'era': e['era'], 'batch': e['batch'],
                     'reference': bool(e['reference']), 'words': e['words'],
                     'rigor': rg, 'rigor_load': rload, 'craft': cg, 'craft_load': cload,
                     'overall': ov, 'action': ACTION[ov], 'findings': rf + cf, 'not_upheld': dropped,
                     'final_check': not (before_rulings or no_final_check)})
    return rows


def strict(row):
    """The stricter reading of the truth guard: every modern guess is large. Shown, not used."""
    rf = [dict(f) for f in row['findings'] if f['dim'] == 'rigor']
    hit = False
    for f in rf:
        if f['kind'] == 'guess':
            f['weight'], hit = SIZE['large'], True
    if not hit:
        return None
    rg, _ = letter(sum(f['weight'] for f in rf), row['words'], True)
    return rg


def main(here, cal_here=None, before_rulings=False, no_final_check=False):
    mod = load('grade_here', os.path.join(HERE, 'grade.py'))
    rows = score(mod, here, os.path.join(here, 'Set.json'), os.path.join(here, 'trust', 'Trust_Results.json'), before_rulings, no_final_check)
    out = 'Grade_Whole_No_Final_Check' if no_final_check else 'Grade_Whole'
    gp = os.path.join(here, 'Grades.json')
    old = {r['id']: r for r in json.load(open(gp, encoding='utf-8'))} if os.path.exists(gp) else {}
    for x in rows:
        o = old.get(x['id'])
        if o:
            x.update({'old_conversion': o['overall'], 'old_conversion_rigor': o['rigor'], 'old_conversion_craft': o['craft'],
                      'old_live': o['old_overall']})
        x['strict_rigor'] = strict(x)
    rows.sort(key=lambda x: (POINTS[x['overall']], x['id']))
    json.dump(rows, open(os.path.join(here, out + '.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    cols = ['id', 'name', 'words', 'rigor', 'rigor_load', 'craft', 'craft_load', 'overall', 'action',
            'old_conversion', 'old_conversion_rigor', 'old_conversion_craft', 'old_live', 'strict_rigor']
    with open(os.path.join(here, out + '.csv' if no_final_check else 'Grades_Whole.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r['id'], 'rigor', r['rigor'], r['rigor_load'], 'craft', r['craft'], r['craft_load'], 'overall', r['overall'], '-', r['action'])
        for f in r['findings']:
            print(' ', f['dim'], f['kind'], f['band'], f['size'], 'bar', f['bar'], '|', f['quote'])
        for f in r['not_upheld']:
            print('  not upheld, not scored:', f['dim'], f['kind'], 'bar', f['bar'], '|', f['quote'])
    if not cal_here:
        return
    cal = score(mod, cal_here, os.path.join(cal_here, 'Set.json'), os.path.join(cal_here, 'trust', 'Trust_Results.json'), before_rulings)
    old25 = {r['id']: r for r in csv.DictReader(open(os.path.join(cal_here, 'Grades.csv'), encoding='utf-8'))}
    for x in cal:
        x['old_conversion'] = old25[x['id']]['overall']
    weak = [x for x in cal if x['old_conversion'] in 'DF']
    summary = {
        'today_new': dict(Counter(x['overall'] for x in rows)), 'today_old': dict(Counter(x.get('old_conversion') for x in rows)),
        'nov25_new': dict(Counter(x['overall'] for x in cal)), 'nov25_old': dict(Counter(x['old_conversion'] for x in cal)),
        'nov25_old_D_or_F_now': dict(Counter(x['overall'] for x in weak)),
        'nov25_kit_new': dict(Counter(x['overall'] for x in cal if x['batch'] != 'before the kit')),
        'nov25_kit_old': dict(Counter(x['old_conversion'] for x in cal if x['batch'] != 'before the kit')),
        'nov25_before_kit_new': dict(Counter(x['overall'] for x in cal if x['batch'] == 'before the kit')),
        'nov25_before_kit_old': dict(Counter(x['old_conversion'] for x in cal if x['batch'] == 'before the kit')),
        'references': [{k: x[k] for k in ('name', 'rigor', 'craft', 'overall', 'old_conversion')} for x in cal if x['reference']],
        'moses_the_black': [{k: x[k] for k in ('rigor', 'craft', 'overall', 'old_conversion')} for x in cal if x['id'] == 'moses-the-black'],
        'bare_set_aside': {'today': sum(1 for x in rows for f in x['findings'] if f['size'] == 'note'),
                           'nov25': sum(1 for x in cal for f in x['findings'] if f['size'] == 'note'),
                           'nov25_bare_all': sum(1 for x in cal for f in x['findings'] if f['kind'] == 'bare')},
    }
    json.dump({'summary': summary, 'rows': [{k: x[k] for k in ('id', 'name', 'batch', 'reference', 'words', 'rigor', 'craft', 'overall', 'old_conversion')} for x in cal]},
              open(os.path.join(here, 'Calibration_Whole.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(json.dumps(summary, indent=0))


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description='Grade one grade folder on the whole text.')
    ap.add_argument('folder')
    ap.add_argument('--calibrate', help='a second grade folder to score the same way, for calibration')
    ap.add_argument('--before-rulings', action='store_true',
                    help='score every held finding, for a grade folder made before the brief review ruled on them')
    ap.add_argument('--no-final-check', action='store_true',
                    help='score the upheld findings of a text that had no final check, for comparison with Brief Kit scores')
    a = ap.parse_args()
    if a.before_rulings and a.no_final_check:
        ap.error('--before-rulings and --no-final-check score different things; give one')
    main(os.path.abspath(a.folder), os.path.abspath(a.calibrate) if a.calibrate else None, a.before_rulings, a.no_final_check)
