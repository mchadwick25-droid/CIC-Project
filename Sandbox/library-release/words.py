"""Word search over every held text. Another engine can take its place: links.py and check.py use only `fold`, `prepare`
and `places`.

  python Sandbox/library-release/words.py <work folder>     make the plain copy that is searched

The plain copy has no case, accents, v/u or i/j, and one space before each word, so one search reaches every spelling.
"""
from __future__ import annotations

import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import store

MAX_LINES = 400_000
WORD = re.compile(r"\w+")
TRANSLATE = str.maketrans({"æ": "ae", "œ": "oe", "ſ": "s", "ß": "ss", "ﬁ": "fi", "ﬂ": "fl", "j": "i", "v": "u", "ς": "σ",
                           "’": "'", "‘": "'"})


def fold(text: str) -> str:
    """Plain words with one space before each, so that ` athanas` is a word beginning."""
    plain = unicodedata.normalize("NFKD", text.lower().translate(TRANSLATE))
    return "".join(f" {w}" for w in WORD.findall("".join(c for c in plain if not unicodedata.combining(c))))


def _fold_file(job: tuple[str, Path]) -> None:
    name, target = job
    target.write_text("\n".join(fold(line) for line in store.lines(name)), encoding="utf-8")


def prepare(work: Path) -> int:
    out = work / "folded"
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(name, out / name) for name in store.names() if not (out / name).exists()
            or (out / name).stat().st_mtime < (store.TEXTS / name).stat().st_mtime]
    with ProcessPoolExecutor(4) as pool:
        for _ in pool.map(_fold_file, jobs, chunksize=4):
            pass
    return len(jobs)


def places(folded: Path, terms: list[str], files: list[str] | None = None) -> dict[str, list[tuple[int, int]]]:
    """Line and byte where the longest word of a term stands, by file. The caller confirms the whole term."""
    keys = sorted({" " + max(t.split(), key=len) for t in terms})
    run = subprocess.run(["rg", "-F", "-o", "-n", "-b", "--no-heading", "--with-filename", "-j", "2",
                          *(x for k in keys for x in ("-e", k)), *(files or ["."])],
                         cwd=folded, capture_output=True, text=True, errors="replace")
    found: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for row in run.stdout.split("\n")[:MAX_LINES]:
        bits = row.split(":", 3)
        if len(bits) == 4:
            found[bits[0].removeprefix("./")].append((int(bits[1]), int(bits[2])))
    return found


if __name__ == "__main__":
    print(prepare(Path(sys.argv[1])), "texts prepared")
