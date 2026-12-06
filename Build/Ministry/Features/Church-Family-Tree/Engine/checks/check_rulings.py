"""Fail when a phrase that holds one of Mark's rulings is gone from its home page (Rulings.md)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROW = re.compile(r"^\|\s*([A-Z]+\d+)\s*\|")


def flat(text: str) -> str:
    return " ".join(text.split())


def rows(ledger: Path):
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if not ROW.match(line):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(cells) != 5:
            raise ValueError(f"a row needs five cells: {line}")
        yield cells[0], cells[3], cells[4]


def missing(root: Path = ROOT):
    lost = []
    for ruling, home, phrase in rows(root / "Rulings.md"):
        page = root / home
        text = flat(page.read_text(encoding="utf-8")) if page.is_file() else ""
        if flat(phrase) not in text:
            lost.append((ruling, home, phrase))
    return lost


def main(root: Path = ROOT) -> int:
    lost = missing(root)
    for ruling, home, phrase in lost:
        print(f"MISSING {ruling} {home}: {phrase}")
    count = sum(1 for _ in rows(root / "Rulings.md"))
    print(f"{count - len(lost)}/{count} rulings hold their line")
    return 1 if lost else 0


if __name__ == "__main__":
    sys.exit(main())
