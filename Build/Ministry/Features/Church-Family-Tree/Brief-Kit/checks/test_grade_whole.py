"""grade_whole.py scores only the findings the brief review upheld, and the final check's.

Run from the repository root:
python -m pytest Build/Ministry/Features/Church-Family-Tree/Brief-Kit/checks/test_grade_whole.py -q
The reads are the one-rulebook calibration's own (three live briefs, 2026-11-28). Its two held scan
findings are the ones the editor's reviews did not uphold ("was at peace and whole again",
Ignatius, bar 15; "and whether it is Lactantius's is disputed", Lactantius, bar 3). The rulings
files are written here, in a scratch folder, for each test.
"""
import importlib.util
import json
import os
import shutil

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *['..'] * 6))
CAL = os.path.join(ROOT, 'Build', 'Ministry', 'Operations', 'Audits', '2026-11-28_one-rulebook', 'calibration')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


GW = load('grade_whole_under_test', os.path.join(HERE, 'grade_whole.py'))
GRADE = load('grade_under_test', os.path.join(HERE, 'grade.py'))

# The calibration reviews' rulings on the two held scan findings (reviews/*_Review.md).
NOT_UPHELD = {('ignatius-of-antioch', 'was at peace and whole again'),
              ('lactantius', "and whether it is Lactantius's is disputed")}


def grade_folder(tmp_path, ids=None, at=None):
    """A copy of the calibration's reads, for the stories named (all three by default)."""
    dest = at or tmp_path / 'grade'
    os.makedirs(dest, exist_ok=True)
    for sub in ('scans', 'listener'):
        shutil.copytree(os.path.join(CAL, sub), os.path.join(dest, sub))
    stories = json.load(open(os.path.join(CAL, 'Set.json'), encoding='utf-8'))
    if ids:
        stories = [s for s in stories if s['id'] in ids]
    json.dump(stories, open(os.path.join(dest, 'Set.json'), 'w', encoding='utf-8'))
    return str(dest)


def every_finding(folder):
    return {r['id']: r['findings'] for r in GW.score(GRADE, folder, os.path.join(folder, 'Set.json'), '', True)}


def write_rulings(folder, change=None, skip=None, final=None, where=None):
    """One ruling for each scan and listener finding: the calibration's own for the scan
    findings, upheld for the listener's unless `change` names it."""
    change, skip, final = change or {}, skip or set(), final or {}
    for sid, findings in every_finding(folder).items():
        rulings = []
        for f in findings:
            if f['source'] not in ('scan', 'listener') or (sid, f['quote']) in skip:
                continue
            ruling = 'not upheld' if (sid, f['quote']) in NOT_UPHELD else 'upheld'
            ruling = change.get((sid, f['quote']), ruling)
            r = {'from': f['source'], 'quote': f['quote'], 'bar': f['bar'], 'ruling': ruling, 'why': 'test'}
            if f['source'] == 'listener':
                r['kind'] = f['kind']
            rulings.append(r)
        out = where(sid) if where else os.path.join(folder, 'reviews')
        os.makedirs(out, exist_ok=True)
        prefix = '' if where else sid + '_'
        json.dump({'story': sid, 'rulings': rulings},
                  open(os.path.join(out, prefix + 'Review_Rulings.json'), 'w', encoding='utf-8'))
        json.dump({'story': sid, 'findings': final.get(sid, [])},
                  open(os.path.join(out, prefix + 'Final_Check_Findings.json'), 'w', encoding='utf-8'))


def graded(folder):
    return {r['id']: r for r in GW.score(GRADE, folder, os.path.join(folder, 'Set.json'), '')}


def test_before_rulings_gives_the_calibration_grades(tmp_path):
    """Scoring every held finding reproduces the calibration's recorded grades."""
    folder = grade_folder(tmp_path)
    rows = {r['id']: r for r in GW.score(GRADE, folder, os.path.join(folder, 'Set.json'), '', True)}
    recorded = {r['id']: r for r in json.load(open(os.path.join(CAL, 'Grade_Whole.json'), encoding='utf-8'))}
    for sid, r in rows.items():
        assert (r['rigor'], r['craft'], r['overall']) == (recorded[sid]['rigor'], recorded[sid]['craft'], recorded[sid]['overall'])
    assert rows['ignatius-of-antioch']['rigor'] == 'B' and rows['lactantius']['rigor'] == 'B'


def test_a_scan_finding_the_review_did_not_uphold_no_longer_lowers_the_grade(tmp_path):
    folder = grade_folder(tmp_path)
    write_rulings(folder)
    rows = graded(folder)
    for sid in ('ignatius-of-antioch', 'lactantius'):
        assert rows[sid]['rigor'] == 'A' and rows[sid]['rigor_load'] == 0.0
        assert [f['quote'] for f in rows[sid]['not_upheld']] == [q for s, q in NOT_UPHELD if s == sid]
        assert all(f['source'] != 'scan' for f in rows[sid]['findings'])
    assert rows['justin-martyr']['rigor'] == 'A'


def test_an_upheld_scan_finding_still_counts(tmp_path):
    folder = grade_folder(tmp_path)
    write_rulings(folder, change={('lactantius', "and whether it is Lactantius's is disputed"): 'upheld'})
    rows = graded(folder)
    assert rows['lactantius']['rigor'] == 'B' and rows['lactantius']['rigor_load'] == 1.0
    assert rows['ignatius-of-antioch']['rigor'] == 'A'


def test_a_listener_finding_the_review_did_not_uphold_no_longer_lowers_the_grade(tmp_path):
    folder = grade_folder(tmp_path)
    thread = ('They thought the same of his own sufferings and those of others like him, he wrote, '
              'and he charged that they cared nothing for the widow, the orphan or the hungry.')
    write_rulings(folder)
    before = graded(folder)['ignatius-of-antioch']
    write_rulings(folder, change={('ignatius-of-antioch', thread): 'not upheld'})
    after = graded(folder)['ignatius-of-antioch']
    assert before['craft'] == 'C' and before['craft_load'] == 5.2
    assert after['craft'] == 'B' and after['craft_load'] < before['craft_load']
    assert [f['kind'] for f in after['not_upheld']] == ['bare', 'thread']


def test_a_finding_the_review_did_not_rule_on_stops_the_run(tmp_path):
    folder = grade_folder(tmp_path)
    write_rulings(folder, skip={('justin-martyr', 'a Jewish man who had fled the recent war')})
    with pytest.raises(SystemExit, match='did not rule on'):
        graded(folder)


def test_no_rulings_file_stops_the_run(tmp_path):
    folder = grade_folder(tmp_path)
    with pytest.raises(SystemExit, match='no Review_Rulings.json'):
        graded(folder)


def test_the_final_check_findings_are_scored(tmp_path):
    folder = grade_folder(tmp_path)
    write_rulings(folder, final={'justin-martyr': [
        {'quote': 'a changed sentence', 'bar': 1, 'why': 'not held'},
        {'quote': 'another changed sentence', 'bar': 20, 'why': 'loses the thread'}]})
    r = graded(folder)['justin-martyr']
    final = [f for f in r['findings'] if f['source'] == 'final']
    assert [(f['dim'], f['kind'], f['size'], f['bar']) for f in final] == [
        ('rigor', 'trust', 'medium', 1), ('craft', 'thread', 'medium', 20)]
    assert r['rigor'] == 'C' and r['rigor_load'] == 3.0  # one medium, 3 points on 690 words


def test_the_rulings_are_found_in_the_story_folder(tmp_path):
    """A story's grade folder, <story>/Grade/, reads <story>/Review_Rulings.json."""
    story = tmp_path / 'lactantius'
    folder = grade_folder(tmp_path, ids={'lactantius'}, at=story / 'Grade')
    write_rulings(folder, where=lambda sid: str(story))
    r = graded(folder)['lactantius']
    assert r['rigor'] == 'A' and len(r['not_upheld']) == 1


def test_no_final_check_scores_the_upheld_findings_without_the_final_check_file(tmp_path):
    """A Kit 3 brief has no final check: its upheld findings are scored, and the row says so."""
    folder = grade_folder(tmp_path)
    write_rulings(folder)
    for f in os.listdir(os.path.join(folder, 'reviews')):
        if f.endswith('Final_Check_Findings.json'):
            os.remove(os.path.join(folder, 'reviews', f))
    with pytest.raises(SystemExit, match='no Final_Check_Findings.json'):
        graded(folder)
    rows = {r['id']: r for r in GW.score(GRADE, folder, os.path.join(folder, 'Set.json'), '', no_final_check=True)}
    assert rows['lactantius']['rigor'] == 'A' and len(rows['lactantius']['not_upheld']) == 1
    assert all(not r['final_check'] for r in rows.values())
