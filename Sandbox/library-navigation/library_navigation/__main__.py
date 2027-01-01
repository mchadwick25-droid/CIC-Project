"""python -m library_navigation build|show|find|stats"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

from . import store


def _one(args):
    path, out, force = args
    try:
        if not force and store.current(path, out):
            return path.name, "kept", None
        r = store.write(path, out)
        return path.name, r["grade"], len(r["sections"])
    except Exception as e:  # noqa: BLE001
        return path.name, "failed", f"{type(e).__name__}: {e}"


def build(args) -> int:
    paths = store.texts()
    if args.file:
        names = {Path(f).name for f in args.file}
        paths = [p for p in paths if p.name in names]
        missing = names - {p.name for p in paths}
        if missing:
            print("not in cic/texts:", ", ".join(sorted(missing)), file=sys.stderr)
            return 1
    if args.first:
        wanted = set(json.loads(Path(args.first).read_text()))
        paths.sort(key=lambda p: (p.name not in wanted, p.name))
    began = time.time()
    tally: Counter = Counter()
    with Pool(args.jobs) as pool:
        for name, state, detail in pool.imap(_one, [(p, args.out, args.force) for p in paths], chunksize=4):
            tally[state] += 1
            if state == "failed":
                print(f"FAILED {name}: {detail}", file=sys.stderr)
    print(f"{len(paths)} texts in {time.time() - began:.0f} s: " + ", ".join(f"{k} {v}" for k, v in sorted(tally.items())))
    return 1 if tally["failed"] else 0


def _line(s: dict) -> str:
    marks = "".join(m for bit, m in ((store.APPARATUS, " (apparatus)"), (store.REPAIRED, " (number read from the sequence)"),
                                     (store.OPEN_END, " (end uncertain)")) if s["flags"] & bit)
    return f"{'  ' * (s['level'] - 1)}{s['ref']}  lines {s['start_line']}-{s['end_line']}  {s['words']:,} words  {s['title']}{marks}"


def _load(args):
    try:
        return store.load(args.file, args.out)
    except FileNotFoundError:
        print(f"no map for {args.file}; run: python -m library_navigation build --file {args.file}", file=sys.stderr)
        return None


def show(args) -> int:
    r = _load(args)
    if r is None:
        return 1
    print(f"{r['file']}: {r['grade']} ({r['method']}), {len(r['sections'])} sections")
    for s in r["sections"]:
        if s["level"] <= args.level and s["ref"].startswith(args.ref):
            print(_line(s))
    if r["gaps"] and not args.ref:
        print("numbers not found: " + "; ".join(f"{k}{a}" + (f"-{b}" if b != a else "") + f" after line {ln}" for k, a, b, ln in r["gaps"]))
    return 0


def find(args) -> int:
    r = _load(args)
    if r is None:
        return 1
    chain = store.enclosing(r, args.line)
    if not chain:
        print(f"line {args.line} is in no section ({r['grade']})")
        return 1
    print(f"cic:{r['file']}:{chain[-1]['ref']}  [{r['grade']}]")
    for s in chain:
        print(_line(s))
    return 0


def stats(args) -> int:
    grades: Counter = Counter()
    cross: Counter = Counter()
    n = size = 0
    for p in sorted(args.out.glob("*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        grades[r["grade"]] += 1
        cross[(r["language"][0], r["grade"])] += 1
        n += len(r["sections"])
        size += p.stat().st_size
    print(f"{sum(grades.values())} texts, {n:,} sections, {size / 1e6:.1f} MB")
    names = ["marked-up", "strong", "partial", "none"]
    print("  ".join(f"{g} {grades[g]}" for g in names))
    langs = Counter()
    for (lang, _), c in cross.items():
        langs[lang] += c
    for lang, total in langs.most_common():
        print(f"{lang}  {total:5d}  " + "  ".join(f"{g} {cross[(lang, g)]}" for g in names))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m library_navigation")
    ap.add_argument("--out", type=Path, default=store.OUT)
    sub = ap.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="map every text, or the named ones; unchanged texts are skipped")
    b.add_argument("--file", action="append")
    b.add_argument("--first", help="JSON list of file names to build first")
    b.add_argument("--force", action="store_true")
    b.add_argument("--jobs", type=int, default=2)
    b.set_defaults(run=build)
    s = sub.add_parser("show", help="the outline of one text")
    s.add_argument("file")
    s.add_argument("--level", type=int, default=9)
    s.add_argument("--ref", default="")
    s.set_defaults(run=show)
    f = sub.add_parser("find", help="the section that holds a line")
    f.add_argument("file")
    f.add_argument("line", type=int)
    f.set_defaults(run=find)
    t = sub.add_parser("stats", help="counts by grade and language")
    t.set_defaults(run=stats)
    args = ap.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
