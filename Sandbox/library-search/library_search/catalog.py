"""What the corpus map says about each source file: author, work, entry, role, date, and which divisions a row covers."""
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from . import paths

SMALL_WORDS = frozenset("of the and in on to a an at for from".split())


@dataclass(frozen=True)
class Row:
    entry: str
    row_id: str
    author: str
    work: str
    role: str
    date: str
    locus_ids: tuple[str, ...]

    @property
    def names_division(self) -> bool:
        """True when the row lists the divisions it covers, and does not just stand for the whole file."""
        return any(x != "whole-file" for x in self.locus_ids)


def named(bound: Sequence[Row], authors_in_file: int) -> Row | None:
    """The row that may name a passage's author and work. A row that stands for a whole file names nothing in a file that
    other rows give to several authors: the passage may be another author's."""
    exact = [r for r in bound if r.names_division]
    usable = exact or (list(bound) if authors_in_file <= 1 else [])
    return next((r for r in usable if r.role == "tradition"), usable[0] if usable else None)


def author_count(rows: Sequence[Row]) -> int:
    return len({r.author for r in rows if r.author})


def display_name(slug: str) -> str:
    """'gregory-of-nyssa' -> 'Gregory of Nyssa'."""
    words = (slug or "").replace("_", " ").replace("-", " ").split()
    return " ".join(w if i and w in SMALL_WORDS else w[:1].upper() + w[1:] for i, w in enumerate(words))


def date_text(date: dict | None) -> str:
    date = date or {}
    start, end = date.get("start"), date.get("end")
    if start is None and end is None:
        return ""
    years = str(start) if start == end or end is None else f"{start if start is not None else '?'}-{end}"
    certainty = date.get("formation_confidence")
    return f"{years} ({certainty})" if certainty else years


def make_row(entry: str, raw: dict) -> Row:
    return Row(entry, str(raw.get("row_id") or ""), str(raw.get("author") or ""), str(raw.get("work") or ""),
               str(raw.get("role") or ""), date_text(raw.get("date")), tuple(str(x) for x in raw.get("locus_ids") or ()))


def load_rows() -> dict[str, list[Row]]:
    """Every corpus-map row by source file."""
    from engine.m9.loader import _corpus_map_docs

    by_file: dict[str, list[Row]] = {}
    for entry, document in sorted(_corpus_map_docs().items()):
        for raw in document.get("works") or []:
            if raw.get("source_file"):
                by_file.setdefault(raw["source_file"], []).append(make_row(entry, raw))
    return by_file


def entry_id(name: str) -> str:
    """A registry code such as 'lpc', or a corpus-map entry id, as the entry id."""
    from engine.m1.registry import load_registry

    world = load_registry().get(name)
    return world["census_id"] if world else name


def bound_rows(rows: list[Row], division: str) -> list[Row]:
    """At most one row for each entry: the row of that entry that covers the division, by the lens's own division test."""
    from cic.engine.passage_finding.search.lens import bound_row

    out = []
    for entry in sorted({r.entry for r in rows}):
        own = [r for r in rows if r.entry == entry]
        found = bound_row([{"row_id": r.row_id, "locus_ids": list(r.locus_ids)} for r in own], division)
        if found is not None:
            out.append(next(r for r in own if r.row_id == found))
    return out


def rows_digest(rows: list[Row]) -> str:
    import hashlib

    return hashlib.sha256(json.dumps([r.__dict__ for r in rows], sort_keys=True, default=list).encode()).hexdigest()


def record_files(records_dir: Path | None = None) -> set[str]:
    """The source files that any record names."""
    import re

    pattern = re.compile(r"cic/texts/([\w\-.]+\.(?:txt|xml))")
    out: set[str] = set()
    for path in sorted((records_dir or paths.REPO_ROOT / "records").rglob("*.md")):
        out.update(pattern.findall(path.read_text(encoding="utf-8", errors="replace")))
    return out
