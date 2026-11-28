"""merge.py points each third-read finding to its own story's Excerpts.md.

Run from the repository root:
python -m pytest Build/Ministry/Features/Church-Family-Tree/Brief-Kit/checks/test_merge.py -q
The reads are the one-rulebook calibration's own (three live briefs, 2026-11-28), copied into a
scratch batch folder with a story folder and an Excerpts.md for each story.
"""
import json
import os
import re
import shutil
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *['..'] * 6))
CAL = os.path.join(ROOT, 'Build', 'Ministry', 'Operations', 'Audits', '2026-11-28_one-rulebook', 'calibration')
MERGE = os.path.join(HERE, 'merge.py')
IDS = ('justin-martyr', 'ignatius-of-antioch', 'lactantius')


def batch(tmp_path, ids=IDS, excerpts=IDS):
    """A batch folder: a story folder per id, and grade-batch-cal/ with the calibration's reads."""
    grade = tmp_path / 'grade-batch-cal'
    for sub in ('packets', 'scans'):
        os.makedirs(grade / sub)
    for name in os.listdir(os.path.join(CAL, 'packets')):
        shutil.copy(os.path.join(CAL, 'packets', name), grade / 'packets' / name)
    for name in ('S01_bare_A.md', 'S01_bare_B.md', 'S01_modern.md', 'third_read_S01.md'):
        text = open(os.path.join(CAL, 'scans', name), encoding='utf-8').read()
        if name.startswith('S01_'):
            blocks = re.split(r'^(?=## )', text, flags=re.M)
            text = ''.join(b for b in blocks if b.split('\n', 1)[0][3:].strip().split('/')[-1] in ids)
        (grade / 'scans' / name).write_text(text, encoding='utf-8')
    for sid in excerpts:
        os.makedirs(tmp_path / sid)
        (tmp_path / sid / 'Excerpts.md').write_text(f'# Excerpts: {sid}\n', encoding='utf-8')
    return grade


def run(grade, *args):
    return subprocess.run([sys.executable, MERGE, str(grade), *args], capture_output=True, text=True, cwd=ROOT)


def blocks(path):
    out = {}
    for b in re.split(r'^## ', open(path, encoding='utf-8').read(), flags=re.M)[1:]:
        out[b.split('\n', 1)[0].strip()] = b
    return out


def test_each_finding_points_to_its_own_story(tmp_path):
    grade = batch(tmp_path)
    r = run(grade)
    assert r.returncode == 0, r.stderr
    got = blocks(grade / 'scans' / 'Third_Read_Packet_S01.md')
    assert len(got) == 5
    for fid, b in got.items():
        sid = re.search(r'^Piece: tree/(\S+)$', b, re.M).group(1)
        src = re.search(r'^Source lines: `(.*)`$', b, re.M).group(1)
        assert os.path.samefile(os.path.join(ROOT, src), tmp_path / sid / 'Excerpts.md')


def test_the_rest_of_the_packet_is_unchanged(tmp_path):
    grade = batch(tmp_path)
    assert run(grade).returncode == 0
    got = blocks(grade / 'scans' / 'Third_Read_Packet_S01.md')
    want = blocks(os.path.join(CAL, 'scans', 'Third_Read_Packet_S01.md'))
    assert set(got) == set(want)
    for fid in want:
        assert re.sub(r'^Source lines: .*\n', '', got[fid], flags=re.M) == want[fid]


def test_finish_holds_the_calibration_findings(tmp_path):
    grade = batch(tmp_path)
    r = run(grade, '--finish')
    assert r.returncode == 0, r.stderr
    got = json.load(open(grade / 'scans' / 'Held_Findings.json', encoding='utf-8'))
    assert got == json.load(open(os.path.join(CAL, 'scans', 'Held_Findings.json'), encoding='utf-8'))


def test_a_story_with_no_excerpts_stops_the_run(tmp_path):
    grade = batch(tmp_path, excerpts=('justin-martyr', 'lactantius'))
    r = run(grade)
    assert r.returncode != 0 and 'no Excerpts.md found for: tree/ignatius-of-antioch' in r.stderr


def test_the_grade_folder_reviews_are_looked_in_first(tmp_path):
    grade = batch(tmp_path)
    os.makedirs(grade / 'reviews')
    (grade / 'reviews' / 'lactantius_Excerpts.md').write_text('x', encoding='utf-8')
    assert run(grade).returncode == 0
    b = blocks(grade / 'scans' / 'Third_Read_Packet_S01.md')
    srcs = {re.search(r'^Source lines: `(.*)`$', x, re.M).group(1) for x in b.values() if 'tree/lactantius' in x}
    assert srcs and all(s.endswith('reviews/lactantius_Excerpts.md') for s in srcs)


def test_excerpts_still_names_one_story(tmp_path):
    grade = batch(tmp_path, ids=('lactantius',), excerpts=())
    one = tmp_path / 'Excerpts_one.md'
    one.write_text('x', encoding='utf-8')
    r = run(grade, '--excerpts', str(one))
    assert r.returncode == 0, r.stderr
    b = blocks(grade / 'scans' / 'Third_Read_Packet_S01.md')
    assert b and all(os.path.samefile(os.path.join(ROOT, re.search(r'^Source lines: `(.*)`$', x, re.M).group(1)), one)
                     for x in b.values())


def test_excerpts_refuses_a_batch(tmp_path):
    grade = batch(tmp_path)
    one = tmp_path / 'Excerpts_one.md'
    one.write_text('x', encoding='utf-8')
    r = run(grade, '--excerpts', str(one))
    assert r.returncode != 0 and 'names one story' in r.stderr


def test_no_excerpts_reproduces_the_calibration_packet(tmp_path):
    grade = batch(tmp_path, excerpts=())
    assert run(grade, '--no-excerpts').returncode == 0
    assert blocks(grade / 'scans' / 'Third_Read_Packet_S01.md') == blocks(os.path.join(CAL, 'scans', 'Third_Read_Packet_S01.md'))
