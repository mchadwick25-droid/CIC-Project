"""Map a lead to the vendored primary passages it names.

Every work a lead can name is listed in WORKS with the one vendored file that
holds it and the division its numbers name in that file's segmenter output.
A lead resolves only inside its own work: a single-work file, or, in a
multi-work volume, the one division that holds the work (Pontius's Life in
ANF 5 is div iv.iii, never the volume's other works). A lead that names a
work with no row here, a file not on the world's shelf, or a division the
edition does not have, is not resolved, and the reason is kept.

A citation of a whole letter, or of a whole treatise, has no finer number.
It resolves to every section of the letter ("whole" scope), and the verify
step names the one or two sections that hold the cited point; a letter longer
than WHOLE_MAX_WORDS is too coarse to read that way and is not resolved.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from index import contract
from index.catalog import TEXTS_DIR

WHOLE_MAX_WORDS = 4000
ANF05 = "anf05_hippolytus-cyprian-caius-novatian.xml"
PONTIUS_DIV = "iv.iii"


@dataclass(frozen=True)
class Work:
    key: str
    title: str
    author: str
    file: str
    kind: str  # "letters", "sections", "books", "anf_chapters"


WORKS: dict[str, Work] = {w.key: w for w in (
    Work("epistulae", "Letters", "Cyprian and his correspondents", "cyprian_epistulae-lat_hartel1871-csel3-tei.txt", "letters"),
    Work("de_lapsis", "On the Lapsed (De lapsis)", "Cyprian", "cyprian_de-lapsis-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("de_unitate", "On the Unity of the Catholic Church (De unitate)", "Cyprian", "cyprian_de-unitate-ecclesiae-catholicae-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("de_mortalitate", "On the Mortality (De mortalitate)", "Cyprian", "cyprian_de-mortalitate-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("de_opere", "On Works and Alms (De opere et eleemosynis)", "Cyprian", "cyprian_de-opere-et-eleemosynis-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("ad_donatum", "To Donatus (Ad Donatum)", "Cyprian", "cyprian_ad-donatum-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("ad_demetrianum", "To Demetrian (Ad Demetrianum)", "Cyprian", "cyprian_ad-demetrianum-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("de_habitu", "On the Dress of Virgins (De habitu virginum)", "Cyprian", "cyprian_de-disciplina-et-habitu-virginum-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("de_dominica", "On the Lord's Prayer (De dominica oratione)", "Cyprian", "cyprian_de-dominica-oratione-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("de_bono", "On the Good of Patience (De bono patientiae)", "Cyprian", "cyprian_de-bono-patientiae-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("de_zelo", "On Jealousy and Envy (De zelo et livore)", "Cyprian", "cyprian_de-zelo-et-livore-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("ad_fortunatum", "To Fortunatus, on exhortation to martyrdom (Ad Fortunatum)", "Cyprian", "cyprian_de-exhortatione-martyrii-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("quod_idola", "That Idols Are Not Gods (Quod idola dii non sint)", "attributed to Cyprian", "cyprian_quod-idola-dii-non-sint-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("testimonia", "Testimonies to Quirinus (Ad Quirinum)", "Cyprian", "cyprian_testimoniorum-libri-tres-adversus-judaeos-lat_hartel1868-csel3-tei.txt", "books"),
    Work("sententiae", "Opinions of the Bishops (Sententiae episcoporum)", "the bishops, each in turn", "cyprian_sententiae-episcoporum-lat_hartel1868-csel3-tei.txt", "sections"),
    Work("pontius_vita", "The Life and Passion of Cyprian", "Pontius the deacon (attributed)", ANF05, "anf_chapters"),
)}


@dataclass
class Target:
    """One resolved citation: the passages it names, in one work."""
    work: str
    file: str
    loci: tuple[str, ...]
    scope: str  # "section" or "whole"
    passage_ids: tuple[str, ...] = field(default_factory=tuple)

    @property
    def key(self) -> str:
        return f"{self.work}:{'+'.join(self.loci)}"


@dataclass
class Resolution:
    status: str  # "resolved" or a failure class
    reason: str = ""
    targets: list[Target] = field(default_factory=list)


@lru_cache(maxsize=None)
def file_passages(out_dir: str, file: str) -> tuple[contract.Passage, ...]:
    return tuple(contract.read_file_passages(Path(out_dir), file) or ())


def body(passages) -> list[contract.Passage]:
    """Running text: no notes, apparatus, file header or front matter, and no
    bare letter-title line (division "letterN", which holds only "letter N")."""
    return [p for p in passages if not p.division_locus.endswith("/notes") and not p.apparatus
            and p.division_locus not in ("header", "front")
            and not re.fullmatch(r"letter\d+", p.division_locus)]


def _last(locus: str) -> str:
    return locus.split("/")[0].split(".")[-1]


def _section_passages(passages, number: int) -> list[contract.Passage]:
    return [p for p in body(passages) if _last(p.division_locus) == f"section{number}"]


@lru_cache(maxsize=None)
def anf_chapter_spans(div_id: str, file: str = ANF05) -> tuple[tuple[int, int, int], ...]:
    """(chapter, byte_start, byte_end) for the numbered paragraphs ("9. ...")
    of one ANF div, read from the vendored XML."""
    data = (TEXTS_DIR / file).read_bytes()
    start = data.find(f'<div2 id="{div_id}"'.encode())
    if start < 0:
        return ()
    end = data.find(b"<div2 ", start + 10)
    end = len(data) if end < 0 else end
    marks = [(int(m.group(1)), start + m.start(1))
             for m in re.finditer(rb'<p class="c(?:19|20)"[^>]*>\s*(\d{1,2})\.\s', data[start:end])]
    spans = []
    for i, (n, at) in enumerate(marks):
        stop = marks[i + 1][1] if i + 1 < len(marks) else end
        spans.append((n, at, stop))
    return tuple(spans)


def resolve_group(work_key: str, numbers: list[int], out_dir: Path, shelf_files: frozenset[str]) -> Resolution:
    if work_key.startswith("other:"):
        return Resolution("other_author", f"cites {work_key[6:]}, not a Cyprianic work; no resolver for it in the gate")
    work = WORKS.get(work_key)
    if work is None:
        return Resolution("no_work_row", f"no vendored file is mapped for work '{work_key}'")
    if work.file not in shelf_files:
        return Resolution("off_shelf", f"{work.file} is not on the world's shelf")
    passages = file_passages(str(out_dir), work.file)
    if not passages:
        return Resolution("no_segmenter_output", f"no passages for {work.file}")
    if not numbers:
        return Resolution("no_number", "the citation carries no number")

    if work.kind == "letters":
        letter, sections = numbers[0], numbers[1:]
        in_letter = [p for p in body(passages) if p.division_locus.split(".")[0] == f"letter{letter}"
                     and ".section" in p.division_locus]
        if not in_letter:
            return Resolution("no_division", f"the edition has no letter {letter}")
        if not sections:
            words = sum(p.word_count for p in in_letter)
            if words > WHOLE_MAX_WORDS:
                return Resolution("too_coarse", f"names all of letter {letter} ({words} words) with no section")
            return Resolution("resolved", targets=[Target(work.key, work.file, (f"letter{letter}",), "whole",
                                                          tuple(p.passage_id for p in in_letter))])
        targets, missing = [], []
        for s in sections:
            hit = [p for p in in_letter if p.division_locus.split("/")[0] == f"letter{letter}.section{s}"]
            if hit:
                targets.append(Target(work.key, work.file, (f"letter{letter}.section{s}",), "section",
                                      tuple(p.passage_id for p in hit)))
            else:
                missing.append(s)
        if not targets:
            return Resolution("no_division", f"letter {letter} has no section {', '.join(map(str, missing))}")
        return Resolution("resolved", f"sections not in the edition: {missing}" if missing else "", targets)

    if work.kind == "books":
        if len(numbers) < 2:
            return Resolution("too_coarse", f"names book {numbers[0]} of the Testimonies with no chapter")
        book, chapters = numbers[0], numbers[1:]
        targets = []
        for c in chapters:
            hit = [p for p in body(passages) if p.division_locus.split("/")[0] == f"book{book}.section{c}"]
            if hit:
                targets.append(Target(work.key, work.file, (f"book{book}.section{c}",), "section",
                                      tuple(p.passage_id for p in hit)))
        if not targets:
            return Resolution("no_division", f"the edition has no book {book} chapter {chapters}")
        return Resolution("resolved", targets=targets)

    if work.kind == "anf_chapters":
        spans = {n: (a, b) for n, a, b in anf_chapter_spans(PONTIUS_DIV, work.file)}
        targets = []
        for n in numbers:
            if n not in spans:
                continue
            a, b = spans[n]
            hit = [p for p in body(passages) if p.byte_start < b and p.byte_end > a
                   and p.division_locus.startswith(PONTIUS_DIV + "/")]
            if hit:
                targets.append(Target(work.key, work.file, (f"{PONTIUS_DIV} chapter {n}",), "section",
                                      tuple(p.passage_id for p in hit)))
        if not targets:
            return Resolution("no_division", f"the Life has no chapter {numbers}")
        return Resolution("resolved", targets=targets)

    targets, missing = [], []
    for s in numbers:
        hit = _section_passages(passages, s)
        if hit:
            targets.append(Target(work.key, work.file, (f"section{s}",), "section", tuple(p.passage_id for p in hit)))
        else:
            missing.append(s)
    if not targets:
        return Resolution("no_division", f"{work.title} has no section {', '.join(map(str, missing))}")
    return Resolution("resolved", f"sections not in the edition: {missing}" if missing else "", targets)


def same_work(work_key: str, passage: contract.Passage) -> bool:
    """The wrong-work check: a passage belongs to the work its lead names."""
    work = WORKS.get(work_key)
    if work is None or passage.file != work.file:
        return False
    if work.kind == "anf_chapters":
        return passage.division_locus.startswith(PONTIUS_DIV + "/")
    if work.kind == "letters":
        return passage.division_locus.startswith("letter")
    return True


def edition_title(work_key: str) -> str:
    """The work's title as its own vendored edition prints it: the file
    header's Title line up to its first parenthesis, or for Pontius the ANF
    div title. This, never a project-written title, is what a card writer
    sees, so no date or fact enters a card through a heading."""
    work = WORKS[work_key]
    if work.kind == "anf_chapters":
        data = (TEXTS_DIR / work.file).read_text(encoding="utf-8")
        m = re.search(rf'<div2 id="{re.escape(PONTIUS_DIV)}"[^>]*title="([^"]+)"', data)
        return m.group(1) if m else ""
    with open(TEXTS_DIR / work.file, encoding="utf-8") as handle:
        first = handle.readline()
    title = first.removeprefix("Title:").strip()
    return title.split(" (")[0].strip()
