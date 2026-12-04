"""build_set.py writes a grade folder's Set.json and packets in the form the readers and merge.py read.

Run from the repository root:
python -m pytest Build/Ministry/Features/Church-Family-Tree/Brief-Kit/checks/test_build_set.py -q
The drafts are the one-rulebook calibration's three live briefs (2026-11-28), each put in a
scratch story folder; the census and the site's tours are small scratch copies.
"""
import importlib.util
import json
import os
import shutil

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *['..'] * 6))
CAL = os.path.join(ROOT, 'Build', 'Ministry', 'Operations', 'Audits', '2026-11-28_one-rulebook', 'calibration')
IDS = ('justin-martyr', 'ignatius-of-antioch', 'lactantius')


@pytest.fixture
def bs(tmp_path):
    spec = importlib.util.spec_from_file_location('build_set_under_test', os.path.join(HERE, 'build_set.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    cal = {s['id']: s for s in json.load(open(os.path.join(CAL, 'Set.json'), encoding='utf-8'))}
    movements = [{'id': i, 'name': cal[i]['name'], 'era': cal[i]['era'], 'kind': 'person', 'major': cal[i]['major']}
                 for i in IDS]
    movements.append({'id': 'josephus', 'name': 'Josephus', 'era': 1, 'kind': 'person'})
    movements.append({'id': 'nicaea', 'name': 'Council of Nicaea', 'era': 2, 'kind': 'major-council'})
    movements.append({'id': 'a-tradition', 'name': 'A tradition', 'era': 1, 'kind': None})
    census = tmp_path / 'census.json'
    census.write_text(json.dumps({'movements': movements}), encoding='utf-8')
    site = tmp_path / 'index.html'
    site.write_text("const TOURS={\n  intro:[\n    {enter:a=>(a.P.entry?a.P.entry.name:a.P.name)==='Josephus'},\n  ],\n};\n",
                    encoding='utf-8')
    mod.CENSUS, mod.SITE = str(census), str(site)
    return mod


def stories(tmp_path, ids=IDS):
    out = []
    for sid in ids:
        os.makedirs(tmp_path / sid)
        src = os.path.join(CAL, 'reviews', sid + '.brief.txt')
        if os.path.exists(src):
            shutil.copy(src, tmp_path / sid / (sid + '.brief.txt'))
        else:
            (tmp_path / sid / (sid + '.brief.txt')).write_text('A draft of five words.\n', encoding='utf-8')
        out.append(str(tmp_path / sid))
    return out


def body(path):
    return open(path, encoding='utf-8').read().split('\n', 1)[1]


def test_packets_match_the_calibration_packets(bs, tmp_path):
    grade = tmp_path / 'grade-batch-cal'
    bs.main([str(grade), *stories(tmp_path)])
    for name in ('S01', 'L01'):
        assert body(grade / 'packets' / f'{name}.md') == body(os.path.join(CAL, 'packets', f'{name}.md'))
        assert open(grade / 'packets' / f'{name}.md', encoding='utf-8').readline() == f'# Packet {name}: batch cal drafts\n'


def test_set_holds_what_grade_and_grade_whole_read(bs, tmp_path):
    grade = tmp_path / 'grade-batch-cal'
    bs.main([str(grade), *stories(tmp_path)])
    got = json.load(open(grade / 'Set.json', encoding='utf-8'))
    cal = json.load(open(os.path.join(CAL, 'Set.json'), encoding='utf-8'))
    assert [r['id'] for r in got] == list(IDS)
    for g, c in zip(got, cal):
        for k in ('id', 'name', 'kind', 'era', 'reference', 'words', 'floor', 'scan', 'major'):
            assert g[k] == c[k], k
        assert g['batch'] == 'cal' and g['tour'] is False
        assert set(g) == set(c)


def test_the_tour_and_the_kinds(bs, tmp_path):
    grade = tmp_path / 'g'
    bs.main([str(grade), *stories(tmp_path, ('josephus', 'nicaea', 'a-tradition')), '--batch', '14',
             '--kind', 'a-tradition=tradition'])
    got = {r['id']: r for r in json.load(open(grade / 'Set.json', encoding='utf-8'))}
    assert got['josephus']['tour'] and not got['nicaea']['tour']
    assert (got['nicaea']['kind'], got['nicaea']['floor'], got['nicaea']['major']) == ('council', 260, True)
    assert (got['a-tradition']['kind'], got['a-tradition']['floor'], got['a-tradition']['batch']) == ('tradition', 300, '14')


def test_a_kind_the_census_does_not_name_stops_the_run(bs, tmp_path):
    with pytest.raises(SystemExit, match='give --kind a-tradition=<kind>'):
        bs.main([str(tmp_path / 'g'), *stories(tmp_path, ('a-tradition',)), '--batch', '1'])


def test_a_new_entry_is_read_from_its_folder(bs, tmp_path):
    (folder,) = stories(tmp_path, ('new-person',))
    json.dump({'id': 'new-person', 'name': 'New Person', 'era': 3, 'kind': 'person'},
              open(os.path.join(folder, 'new-person.entry.json'), 'w', encoding='utf-8'))
    bs.main([str(tmp_path / 'grade-batch-9'), folder])
    (r,) = json.load(open(tmp_path / 'grade-batch-9' / 'Set.json', encoding='utf-8'))
    assert (r['name'], r['era'], r['batch'], r['words']) == ('New Person', 3, '9', 5)


def test_no_batch_and_no_draft_stop_the_run(bs, tmp_path):
    with pytest.raises(SystemExit, match='give --batch'):
        bs.main([str(tmp_path / 'g'), *stories(tmp_path, ('justin-martyr',))])
    os.makedirs(tmp_path / 'lactantius')
    with pytest.raises(SystemExit, match='no draft'):
        bs.main([str(tmp_path / 'grade-batch-1'), str(tmp_path / 'lactantius')])


def in_parts(tmp_path, titles='At the table\nBefore the governor\n'):
    folder = tmp_path / 'a-tradition'
    os.makedirs(folder)
    one, two = 'They met at dawn. They shared bread.', 'A governor questioned them. They held on.'
    (folder / 'a-tradition.part1.txt').write_text(one + '\n', encoding='utf-8')
    (folder / 'a-tradition.part2.txt').write_text(two + '\n', encoding='utf-8')
    (folder / 'a-tradition.brief.txt').write_text(one + '\n\n' + two + '\n', encoding='utf-8')
    if titles:
        (folder / 'a-tradition.titles.txt').write_text(titles, encoding='utf-8')
    return folder, one, two


def test_a_story_in_parts_is_given_whole_and_part_by_part(bs, tmp_path):
    folder, one, two = in_parts(tmp_path)
    grade = tmp_path / 'grade-batch-9'
    bs.main([str(grade), str(folder), '--kind', 'a-tradition=tradition'])
    (r,) = json.load(open(grade / 'Set.json', encoding='utf-8'))
    assert r['words'] == 14 and r['parts'] == [{'title': 'At the table', 'words': 7},
                                               {'title': 'Before the governor', 'words': 7}]
    whole = f'Part 1: At the table\n\n{one}\n\nPart 2: Before the governor\n\n{two}\n'
    assert body(grade / 'packets' / 'S01.md') == f'\n## tree/a-tradition\n\nA tradition\n\n{whole}'
    assert body(grade / 'packets' / 'L01.md') == f'\n## a-tradition\n\nA tradition\n\n{whole}'
    assert body(grade / 'packets' / 'P01.md') == f'\n## a-tradition.part1\n\nA tradition\n\nAt the table\n\n{one}\n'
    assert body(grade / 'packets' / 'P02.md') == f'\n## a-tradition.part2\n\nA tradition\n\nBefore the governor\n\n{two}\n'
    assert not os.path.exists(grade / 'packets' / 'P03.md')


def test_parts_that_do_not_match_their_draft_or_titles_stop_the_run(bs, tmp_path):
    folder, one, two = in_parts(tmp_path, titles=None)
    run = [str(tmp_path / 'grade-batch-9'), str(folder), '--kind', 'a-tradition=tradition']
    with pytest.raises(SystemExit, match='no a-tradition.titles.txt'):
        bs.main(run)
    (folder / 'a-tradition.titles.txt').write_text('At the table\n', encoding='utf-8')
    with pytest.raises(SystemExit, match='1 titles in a-tradition.titles.txt for 2 parts'):
        bs.main(run)
    (folder / 'a-tradition.brief.txt').write_text(one + '\n', encoding='utf-8')
    with pytest.raises(SystemExit, match='not its parts in order'):
        bs.main(run)
    os.remove(folder / 'a-tradition.part2.txt')
    with pytest.raises(SystemExit, match='two or three parts'):
        bs.main(run)
