"""Build a batch's grade folder: the set of drafts and the packets the grade's readers read.

Run from the repository root, once every draft of the batch is written (Kit, Part 3, step 4):
python Build/Ministry/Features/Church-Family-Tree/Brief-Kit/checks/build_set.py <grade folder> <story folder>... [--batch <n>] [--kind <slug>=<kind>]
Each story folder is named for its slug and holds the draft `<slug>.brief.txt`. The name, era and
links come from the census entry, or from the folder's `<slug>.entry.json` for a new entry. A
census kind other than person or major-council needs `--kind <slug>=<kind>`, the kind kit's name.
The batch is taken from a grade folder named `grade-batch-<n>`, else from --batch. Reads only the
story folders, the census and the site's tour; writes, in the grade folder, Set.json for grade.py
and grade_whole.py, the scan packet packets/S01.md for the bare and modern readers and merge.py,
and the listener packet packets/L01.md for checks/listener.md.
A story told in parts (kinds/tradition.md) also holds `<slug>.part1.txt`, `<slug>.part2.txt` and
so on, and `<slug>.titles.txt`, one part title a line. Its draft must be those parts in order. In
both packets its text is the parts in order, each under its title; and each part gets a packet of
its own, packets/P01.md and on, for a listener who hears that part and nothing else.
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 6))
CENSUS = os.path.join(ROOT, 'cic-website', 'data', 'world-census.json')
SITE = os.path.join(ROOT, 'cft-website', 'index.html')
KINDS = os.path.join(ROOT, 'Build', 'Ministry', 'Features', 'Church-Family-Tree', 'Brief-Kit', 'kinds')
CENSUS_KIND = {'person': 'person', 'major-council': 'council'}
# The length floor: about two minutes at the kind kit's pace (150 words a minute, 130 for a
# council). A kind kit that names no floor, such as story or connection-note, has none.
FLOOR = {'person': 300, 'council': 260, 'tradition': 300, 'era': 300}


def tour_ids(movements):
    """The census ids of the people the site's tours open (cft-website/index.html, TOURS)."""
    text = open(SITE, encoding='utf-8').read()
    start = text.find('const TOURS={')
    if start < 0:
        raise SystemExit('no TOURS in ' + os.path.relpath(SITE, ROOT))
    block = text[start:text.find('\n};', start)]
    names = set(re.findall(r"name\)?===['\"]([^'\"]+)['\"]", block))
    return {m['id'] for m in movements.values() if m.get('name') in names}


def story(folder, movements, kinds):
    slug = os.path.basename(os.path.normpath(folder))
    brief = os.path.join(folder, slug + '.brief.txt')
    if not os.path.exists(brief):
        raise SystemExit(f'{slug}: no draft at {os.path.relpath(brief, ROOT)}')
    text = open(brief, encoding='utf-8').read().strip()
    parts = story_parts(folder, slug, text)
    entry = movements.get(slug)
    if entry is None:
        new = os.path.join(folder, slug + '.entry.json')
        if not os.path.exists(new):
            raise SystemExit(f'{slug}: not in the census and no {slug}.entry.json in its folder')
        entry = json.load(open(new, encoding='utf-8'))
    kind = kinds.get(slug) or CENSUS_KIND.get(entry.get('kind'))
    if kind is None:
        raise SystemExit(f"{slug}: census kind {entry.get('kind')!r}; give --kind {slug}=<kind>")
    if not os.path.exists(os.path.join(KINDS, kind + '.md')):
        raise SystemExit(f'{slug}: no kind kit kinds/{kind}.md')
    return entry, kind, text, os.path.relpath(brief, ROOT), parts


def story_parts(folder, slug, text):
    """The (title, text) of each part of a story told in parts, in order; [] for any other story."""
    texts = []
    while os.path.exists(os.path.join(folder, f'{slug}.part{len(texts) + 1}.txt')):
        texts.append(open(os.path.join(folder, f'{slug}.part{len(texts) + 1}.txt'), encoding='utf-8').read().strip())
    if not texts:
        return []
    if len(texts) < 2:
        raise SystemExit(f'{slug}: a story told in parts has two or three parts; found only {slug}.part1.txt')
    if ' '.join(texts).split() != text.split():
        raise SystemExit(f'{slug}: {slug}.brief.txt is not its parts in order; make it from them again')
    named = os.path.join(folder, slug + '.titles.txt')
    if not os.path.exists(named):
        raise SystemExit(f'{slug}: no {slug}.titles.txt, one part title a line')
    titles = [t.strip() for t in open(named, encoding='utf-8').read().splitlines() if t.strip()]
    if len(titles) != len(texts):
        raise SystemExit(f'{slug}: {len(titles)} titles in {slug}.titles.txt for {len(texts)} parts')
    return list(zip(titles, texts))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build a batch's grade folder from its story folders.")
    ap.add_argument('grade')
    ap.add_argument('stories', nargs='+')
    ap.add_argument('--batch')
    ap.add_argument('--kind', action='append', default=[], help='<slug>=<kind>, for a census kind other than person or major-council')
    a = ap.parse_args(argv)
    grade = os.path.abspath(a.grade)
    m = re.fullmatch(r'grade-batch-(.+)', os.path.basename(os.path.normpath(grade)))
    batch = a.batch or (m.group(1) if m else None)
    if not batch:
        raise SystemExit('give --batch, or name the grade folder grade-batch-<n>')
    kinds = dict(k.split('=', 1) for k in a.kind)
    movements = {x['id']: x for x in json.load(open(CENSUS, encoding='utf-8'))['movements']}
    tour = tour_ids(movements)
    rows, texts, cold = [], {}, []
    for folder in a.stories:
        entry, kind, text, where, parts = story(os.path.abspath(folder), movements, kinds)
        slug = os.path.basename(os.path.normpath(folder))
        if slug in texts:
            raise SystemExit(f'{slug}: named twice')
        home = movements.get(entry.get('toldWithin') or '', {})
        texts[slug] = '\n\n'.join(f'Part {n}: {title}\n\n{part}' for n, (title, part) in enumerate(parts, 1)) or text
        cold += [(f'{slug}.part{n}', entry.get('name', slug), title, part) for n, (title, part) in enumerate(parts, 1)]
        rows.append({
            'id': slug, 'name': entry.get('name', slug), 'kind': kind, 'era': entry.get('era'),
            'batch': batch, 'reference': False, 'words': len(text.split()), 'floor': FLOOR.get(kind, 0),
            'scan': 'this audit', 'text_from': where,
            'tour': slug in tour, 'major': kind == 'council' or bool(entry.get('major')),
            'home': entry.get('toldWithin') or '',
            'home_built': home.get('status') == 'Built & Live',
            'home_living': bool(home.get('living')),
        })
        if parts:
            rows[-1]['parts'] = [{'title': title, 'words': len(part.split())} for title, part in parts]
    os.makedirs(os.path.join(grade, 'packets'), exist_ok=True)
    json.dump(rows, open(os.path.join(grade, 'Set.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    for name, prefix in (('S01', 'tree/'), ('L01', '')):
        with open(os.path.join(grade, 'packets', name + '.md'), 'w', encoding='utf-8') as f:
            f.write(f'# Packet {name}: batch {batch} drafts\n')
            for r in rows:
                f.write(f"\n## {prefix}{r['id']}\n\n{r['name']}\n\n{texts[r['id']]}\n")
    for n, (pid, name, title, part) in enumerate(cold, 1):
        with open(os.path.join(grade, 'packets', f'P{n:02d}.md'), 'w', encoding='utf-8') as f:
            f.write(f'# Packet P{n:02d}: batch {batch}, one part heard by itself\n\n## {pid}\n\n{name}\n\n{title}\n\n{part}\n')
    print(len(rows), 'stories; words', min(r['words'] for r in rows), 'to', max(r['words'] for r in rows),
          '; wrote Set.json, packets/S01.md, packets/L01.md' + (f' and P01.md to P{len(cold):02d}.md' if cold else ''),
          'in', os.path.relpath(grade, ROOT))


if __name__ == '__main__':
    main(sys.argv[1:])
