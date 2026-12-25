"""Divisions of a file that carries its own markup (ThML, TEI, USFX), with the
file's own division ids, and of a plain file with a curated division scheme."""
from __future__ import annotations

import hashlib
import re
import sys
from bisect import bisect_right
from pathlib import Path

_ANSWERING = Path(__file__).resolve().parents[2] / "answering-library"
if str(_ANSWERING) not in sys.path:
    sys.path.insert(0, str(_ANSWERING))

from answering_library import curation, markup, segment  # noqa: E402

from .sections import TITLE_LIMIT, Outline, Section, text_hash  # noqa: E402


CODES = frozenset(segment.filename_codes.__globals__["LANGUAGE_CODES"]) | frozenset(
    "gla gle gml moh zul orv pro isl wam mal xcl srp ang got wel lit lav est slk slv bul sqi tur fas san tam hin nah grn que aym "
    "chr oji cre dak haw mri smo ton fij swa amh kat jpn zho kor vie ind msa jav mlg yor ibo hau twi ewe".split())


def languages(filename: str, raw: str) -> list[str]:
    m = re.search(r"-([a-z]{3}(?:-[a-z]{3})*)(?=_|\.[a-z]+$)", filename)
    named = [c for c in m.group(1).split("-") if c in CODES] if m else []
    codes = segment.codes_for(filename, raw)
    return named + [c for c in codes if c not in named] or ["eng"]


_NUMBERED_DIV = re.compile(r"<div[1-9]\b")


def is_marked(path: Path, raw: str) -> bool:
    return path.suffix == ".xml" or markup.looks_like_markup(raw)


def _visible_hash(text: str, pos: int) -> str:
    return hashlib.sha1(re.sub(r"[\W_]+", "", text[pos:pos + 2000]).lower()[:200].encode()).hexdigest()


def build_marked(raw: str) -> Outline | None:
    """The markup's own division tree, or None when the file marks no divisions."""
    start = segment._header_chars(raw)
    doc = markup.parse(raw, start)
    bounds = doc.boundaries
    if any(_NUMBERED_DIV.match(raw, b.raw_pos) for b in bounds):
        bounds = [b for b in bounds if _NUMBERED_DIV.match(raw, b.raw_pos)]
    if not bounds:
        return None
    top = min(b.level for b in bounds) - 1
    newlines = [m.start() for m in re.finditer("\n", raw)]
    main = doc.main.text
    counts: dict[str, int] = {}
    secs: list[Section] = []
    n = len(bounds)
    end_index = [n] * n
    stack: list[int] = []
    for k, b in enumerate(bounds):
        while stack and bounds[stack[-1]].level >= b.level:
            end_index[stack.pop()] = k
        stack.append(k)
    for k, b in enumerate(bounds):
        e = end_index[k]
        main_end = bounds[e].main_pos if e < n else len(main)
        raw_end = bounds[e].raw_pos if e < n else len(raw)
        first = bisect_right(newlines, b.raw_pos - 1)
        last = bisect_right(newlines, raw_end - 1)
        if e < n and last > first and not raw[newlines[last - 1] + 1:raw_end].strip():
            last -= 1
        elif e == n:
            last = max(first, len(newlines) - (1 if raw.endswith("\n") else 0))
        counts[b.locus] = counts.get(b.locus, 0) + 1
        ref = b.locus if counts[b.locus] == 1 else f"{b.locus}~{counts[b.locus]}"
        title = " ".join(b.title.split())
        secs.append(Section(ref, b.level - top, title[:TITLE_LIMIT * 2], first, last, len(main[b.main_pos:main_end].split()),
                            b.apparatus, _visible_hash(main, b.main_pos)))
    return Outline("markup", "marked-up", secs, [], {"words": len(main.split())})


def strip_tags(raw: str) -> str:
    """Tags blanked out, line numbers kept."""
    return re.sub(r"<[^<>]{1,2000}>", lambda m: "\n" * m.group(0).count("\n"), raw)


def build_curated(path: Path, raw: str, langs: list[str]) -> Outline | None:
    """The divisions of a hand-made curation file, when one applies to this text."""
    try:
        cur = curation.for_file(path.name)
        if cur is None:
            return None
        lines = raw.split("\n")
        res = curation.resolve(cur, lines, [cur.language] if cur.language else langs)
    except curation.CurationError:
        return None
    divs = [d for d in res.divisions if d.origin not in ("header", "pack")]
    if len(divs) < 2:
        return None
    pref = [0]
    for ln in lines:
        pref.append(pref[-1] + len(ln.split()))
    counts: dict[str, int] = {}
    secs = []
    for k, d in enumerate(divs):
        level = d.locus.count("/") + 1
        end = next((x.start for x in divs[k + 1:] if not x.locus.startswith(d.locus + "/")), divs[-1].end)
        while end > d.start + 1 and not lines[end - 1].strip():
            end -= 1
        counts[d.locus] = counts.get(d.locus, 0) + 1
        ref = d.locus if counts[d.locus] == 1 else f"{d.locus}~{counts[d.locus]}"
        printed = " ".join((d.title or lines[d.start]).split())[:TITLE_LIMIT]
        secs.append(Section(ref, level, printed, d.start, end - 1, pref[end] - pref[d.start], d.apparatus,
                            text_hash(lines, d.start, end - 1)))
    return Outline("curated", "strong", secs, [], {"words": pref[-1]})
