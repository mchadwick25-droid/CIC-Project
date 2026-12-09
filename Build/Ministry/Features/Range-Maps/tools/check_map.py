"""Set every quoted run in a range map beside its source file, with no judgment (steps/check.md).

    python tools/check_map.py <map file>

It reads each table whose header has an "own lines" column and a "file and lines" column, and prints:

- `look`   the quoted words are not found inside the cited lines, with no margin (a scan's Greek or Latin may not match letter for letter);
- `file`   a row names no Library file that exists, or no lines;
- `rows`   a row id is used twice, or a sub-question has no Positions table.

Exit 1 when any line but `look` is printed. The word matching is the Church Family Tree's own
(`../Church-Family-Tree/Engine/checks/check_record.py`), so both projects hold quotes to one test.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "Church-Family-Tree" / "Engine" / "checks"))
import check_record as cr  # noqa: E402

SUB = re.compile(r"(?m)^## (C\d+\.S\d+)\b.*$")
ROW = re.compile(r"^R\d+$")


def tables(text: str):
    """Every table in the text, with the sub-question heading it sits under."""
    current, rows, out = None, [], []
    for line in text.splitlines() + [""]:
        s = line.strip()
        if s.startswith("|"):
            if not re.fullmatch(r"\|[\s:|-]+\|?", s):
                rows.append([c.strip() for c in s.strip("|").split("|")])
            continue
        if rows:
            out.append((current, rows))
            rows = []
        if m := SUB.match(line):
            current = m.group(1)
    return out


LINES = re.compile(r"(\d+)\s*[-–]\s*(\d+)|(\d+)")


def runs(cell: str) -> list[str]:
    """Every quoted run in a cell, split where words are left out, of any length but a stray letter or two."""
    quoted = re.findall(r'"([^"]+)"', cell)
    parts = [part for q in quoted for part in re.split(r"…|\.\.\.|\[[^\]]*\]", q)]
    return [p for p in (cr.letters(part) for part in parts) if len(p) >= 3]


def exact(path: Path, first: int, last: int, cache: dict[Path, list[str]]) -> str:
    """The cited lines only, with no margin: a quote must sit inside the lines it names."""
    lines = cache.setdefault(path, path.read_text(encoding="utf-8", errors="replace").splitlines())
    return cr.letters("\n".join(lines[max(first - 1, 0): last]))


def cited(where: str) -> list[tuple[Path, int, int]]:
    """Each Library file named in backticks, with each line or range that follows it before the next file."""
    out: list[tuple[Path, int, int]] = []
    parts = where.split("`")
    for name, tail in zip(parts[1::2], parts[2::2] + [""] * len(parts)):
        for path in cr.resolve(name):
            for a, b, c in LINES.findall(tail):
                out.append((path, int(a), int(b)) if a else (path, int(c), int(c)))
    return out


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    cache: dict[Path, list[str]] = {}
    out: list[str] = []
    seen: set[str] = set()
    mapped: set[str] = set()
    for sub, rows in tables(text):
        header = [h.lower() for h in rows[0]]
        words_at = cr.column(header, "own lines")
        where_at = cr.column(header, "file and lines")
        if words_at is None or where_at is None:
            continue
        if sub:
            mapped.add(sub)
        for row in rows[1:]:
            if not row or not ROW.match(row[0]):
                continue
            if row[0] in seen:
                out.append(f"rows  {row[0]} is used twice")
            seen.add(row[0])
            if max(words_at, where_at) >= len(row):
                out.append(f"rows  {row[0]} has too few cells")
                continue
            where = row[where_at]
            places = cited(where)
            if not places:
                out.append(f"file  {row[0]}: no Library file or no lines in \"{where[:70]}\"")
                continue
            held = [exact(p, a, b, cache) for p, a, b in places]
            missing = [f for f in runs(row[words_at]) if not any(f in t for t in held)]
            if missing:
                out.append(f"look  {row[0]}: not found at its lines: \"{missing[0][:50]}\" ({where[:60]})")
    for sub in SUB.findall(text):
        if sub not in mapped:
            out.append(f"rows  {sub} has no Positions table")
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    lines = check(Path(argv[1]))
    for line in lines:
        print(line)
    print(f"{len(lines)} line(s)")
    return 1 if any(not line.startswith("look") for line in lines) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
