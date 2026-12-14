"""The scholarship that may signpost, and how its pages are read.

Only works on the world's own shelf, in its context role, are listed. Each
entry names the file, the stretch that is the scholar's treatment of the
subject, how the scholar prints letter numbers, and the date used to mark
pre-1930 work "dated".
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from index import contract
from index.catalog import TEXTS_DIR

DATED_BEFORE = 1930


@dataclass(frozen=True)
class Scholar:
    key: str
    name: str
    title: str
    year: int
    file: str
    first_line: int
    last_line: int
    style: str  # "arabic" (Benson: "Ep. 55. 3") or "roman" (Duchesne: "Ep. LV, 8")
    whole_stretch: bool  # True: the stretch is one division and is taken whole

    @property
    def dated(self) -> bool:
        return self.year < DATED_BEFORE


SCHOLARS: dict[str, Scholar] = {s.key: s for s in (
    Scholar("benson", "Edward White Benson", "Cyprian: His Life, His Times, His Work", 1897,
            "benson_cyprian-his-life-his-times-his-work_1897.txt", 1880, 31126, "arabic", False),
    Scholar("duchesne", "Louis Duchesne", "Histoire ancienne de l'Eglise, tome 1, chapitre XX", 1907,
            "duchesne_histoire-ancienne-de-leglise-tome1-fra_3e-ed1907.txt", 14126, 15735, "roman", True),
)}


@lru_cache(maxsize=None)
def lines_of(file: str) -> tuple[str, ...]:
    return tuple((TEXTS_DIR / file).read_text(encoding="utf-8").split("\n"))


@lru_cache(maxsize=None)
def line_starts(file: str) -> tuple[int, ...]:
    data = (TEXTS_DIR / file).read_bytes()
    starts = [0]
    for m in re.finditer(b"\n", data):
        starts.append(m.end())
    return tuple(starts)


def byte_to_line(file: str, offset: int) -> int:
    import bisect
    return bisect.bisect_right(line_starts(file), offset)


def sections(scholar: Scholar, out_dir: Path) -> list[tuple[str, str, int, int]]:
    """(locus, title, first_line, last_line) of the segmenter's divisions
    inside the scholar's stretch, in file order."""
    passages = contract.read_file_passages(out_dir, scholar.file) or []
    spans: dict[str, list] = {}
    for p in passages:
        if p.division_locus.endswith("/notes"):
            continue
        first, last = byte_to_line(scholar.file, p.byte_start), byte_to_line(scholar.file, max(p.byte_start, p.byte_end - 1))
        if last < scholar.first_line or first > scholar.last_line:
            continue
        span = spans.setdefault(p.division_locus, [p.division_title, first, last])
        span[1], span[2] = min(span[1], first), max(span[2], last)
    out = [(locus, title, max(first, scholar.first_line), min(last, scholar.last_line))
           for locus, (title, first, last) in spans.items()]
    out.sort(key=lambda s: s[2])
    # Divisions are contiguous in the file: each runs to the line before the next one starts.
    fixed = []
    for i, (locus, title, first, last) in enumerate(out):
        end = out[i + 1][2] - 1 if i + 1 < len(out) else scholar.last_line
        fixed.append((locus, title, first, max(first, end)))
    return fixed


_HEAD_LEFT = re.compile(r"^\s*(\d{1,3})\s{2,}[A-Z][A-Z'’.,\s-]{8,}$")
_HEAD_RIGHT = re.compile(r"^[A-Z0-9IVX][A-Z'’.,\sIVX0-9-]{8,}\s{2,}(\d{1,3})\s*$")


def page_at(file: str, line: int) -> int | None:
    """The printed page a line sits on, read from the nearest running head
    above it ("246  EXPANSION OF ..." or "... ALTRUISM.  247")."""
    lines = lines_of(file)
    for n in range(line - 1, max(0, line - 80), -1):
        text = lines[n - 1].rstrip()
        m = _HEAD_LEFT.match(text) or _HEAD_RIGHT.match(text)
        if m:
            return int(m.group(1))
    return None


def _is_head(text: str) -> bool:
    text = text.rstrip()
    return bool(_HEAD_LEFT.match(text) or _HEAD_RIGHT.match(text))


def page_span(file: str, line: int, max_lines: int = 90) -> tuple[int, int]:
    """First and last line of the printed page a line sits on: from its
    running head to the line before the next one (at most max_lines either
    way when a head is missing)."""
    lines = lines_of(file)
    first = line
    for n in range(line, max(0, line - max_lines), -1):
        if _is_head(lines[n - 1]):
            first = n
            break
    else:
        first = max(1, line - 40)
    last = line
    for n in range(line + 1, min(len(lines), line + max_lines) + 1):
        if _is_head(lines[n - 1]):
            last = n - 1
            break
    else:
        last = min(len(lines), line + 10)
    return first, last
