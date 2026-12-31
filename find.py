#!/usr/bin/env python3
"""Search the picture library, and copy pictures into an episode.

  python3 find.py carthage mosaic            pictures whose record has every word
  python3 find.py --most-used                pictures used in more than one film, most used first
  python3 find.py --copy <id> <episode dir>  copy one picture and its record into an episode
"""
import json, pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
PICTURES = json.loads((HERE / 'library.json').read_text(encoding='utf-8'))


def show(pictures):
    for p in pictures:
        films = ', '.join(u['film'] for u in p['used_in'])
        print(f"{p['id']}  {p['width']}x{p['height']}\n  {p['caption']}\n  {p['credit']}  {p['source']}\n  used in {len(p['used_in'])}: {films}\n")


def search(words):
    show(p for p in PICTURES if all(w.lower() in json.dumps(p, ensure_ascii=False).lower() for w in words))


def most_used():
    repeated = [p for p in PICTURES if len(p['used_in']) > 1]
    show(sorted(repeated, key=lambda p: -len(p['used_in'])))


def copy(picture_id, episode):
    p = next((p for p in PICTURES if p['id'] == picture_id), None)
    if p is None:
        sys.exit(f'no picture {picture_id}')
    episode = pathlib.Path(episode)
    name = pathlib.Path(p['file']).name
    (episode / 'pictures').mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / p['file'], episode / 'pictures' / name)
    index = episode / 'pictures.json'
    records = json.loads(index.read_text(encoding='utf-8')) if index.exists() else {}
    records[name] = {k: p[k] for k in ('caption', 'credit', 'source', 'note', 'from', 'changed') if k in p}
    index.write_text(json.dumps(records, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'copied {name}')


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == '--copy':
        copy(args[1], args[2])
    elif args == ['--most-used']:
        most_used()
    elif args and not args[0].startswith('--'):
        search(args)
    else:
        sys.exit(__doc__)
