"""Check a brief's record against itself and the Library, with no judgment (steps/coordinator.md).

    python checks/check_record.py <brief folder>
    python checks/check_record.py --research <brief folder>

It prints one line for each thing out of step:

- `evidence` a sentence of the brief has no row in `Evidence.md`, or a row has no sentence;
- `site`     the brief speaks of the site (`Length.md`, Pointing);
- `source`   a source the brief's rows stand on is missing from the handover, or one listed there is unused;
- `core`     a core row (`Focus.md`, Their own weight) is neither told nor listed under Told elsewhere,
             or one of their own sources in Sources held has no core rows;
- `quote`    a quote's Rendered from does not fit its original: the printed English where the original
             is given, or a language where none is (`standard/rigor.md`, Quotes);
- `date`     a year the Dates table works out as "about" is told without it (`standard/rigor.md`, Dates);
- `came`     the research lists nothing under What came of them (`Focus.md`, Their own weight).

A core row the brief sends to its home under Told elsewhere is printed as `look`, for the source
checker to weigh (steps/source-check.md). So is each row told in the checked brief (`checked/`,
kept by `tally.py`) that is no longer told, for the recheck to weigh: out by weight, or cut for length.

It also sets each research row's own words, and each offered quote's original, beside its source
file at the lines it cites. Words it does not find there are printed as `look`, for the checker to
open first: a scan's Greek or Latin often will not match letter for letter.

`--research` runs only the tests on the research file, before any brief is written: the words
beside the Library, the core rows of their own sources, and what came of them. Exit 1 when any line but `look` is printed.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_brief  # noqa: E402

TEXTS = check_brief.REPO / "cic" / "texts"
MARGIN = 3
SITE = re.compile(
    r"\b(?:(?:his|her|its|their|this|another) own (?:page|brief|entry|place)|told (?:elsewhere|on its own)|"
    r"(?:this|another|the next) (?:page|brief)|the card|on this site|see also|the link)\b",
    re.I,
)
RANGE = re.compile(r"(\d{2,})\s*[-–]\s*(\d{2,})|(?<![\w.])(\d{3,})(?![\w.])")
SOURCE_ID = re.compile(r"\bS\d+[a-z]?\b")
PATH = re.compile(r"`([^`]+)`")
ROW_ID = re.compile(r"\bR\d+\b")
OWN = re.compile(r"^(?:their |his |her |its )?own\b", re.I)
ABOUT = re.compile(r"\babout (\d{2,4})\b", re.I)


def column(header: list[str], word: str) -> int | None:
    """The first column whose name holds `word`."""
    return next((i for i, name in enumerate(header) if word in name.lower()), None)


def table_after(text: str, heading: str | None) -> list[list[str]]:
    """The cells of the first table under `heading` (or the first table of the file), header row first."""
    if heading:
        found = re.search(rf"(?m)^#+\s+{re.escape(heading)}.*$", text)
        if not found:
            return []
        text = text[found.end():]
        text = text[: m.start()] if (m := re.search(r"(?m)^#+\s", text)) else text
    rows: list[list[str]] = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            if not re.fullmatch(r"\|[\s:|-]+\|?", line.strip()):
                rows.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif rows:
            break
    return rows


def letters(text: str) -> str:
    """Only the letters and digits, lower case, with u for v and i for j: markup, notes and punctuation do not count."""
    text = re.sub(r"<note\b.*?</note>", " ", text, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = text.lower().replace("æ", "ae").replace("œ", "oe").replace("v", "u").replace("j", "i")
    return "".join(ch for ch in text if ch.isalnum())


def resolve(name: str) -> list[Path]:
    """A path, or a short form such as `anf01…xml`, to the Library files it names."""
    name = name.strip().removeprefix("cic/texts/")
    if "…" in name or "..." in name:
        head, tail = re.split(r"…|\.\.\.", name, maxsplit=1)
        return sorted(TEXTS.glob(f"{head}*{tail}"))
    return [TEXTS / name] if (TEXTS / name).is_file() else []


def source_files(research: str) -> dict[str, list[Path]]:
    files: dict[str, list[Path]] = {}
    for row in table_after(research, "Sources held")[1:]:
        found = [p for cell in row for name in PATH.findall(cell) for p in resolve(name)]
        files[row[0]] = found
    return files


def named_files(where: str, held: list[Path]) -> list[Path]:
    """Files a row names by a bare word before its lines, such as `npnf201 29577-29618` or `Gebhardt 738-746`."""
    words = {w.lower() for w in re.findall(r"([A-Za-z][\w-]{3,})(?: file)?\s+\d{2,}", where)}
    found = [p for p in held if any(w in p.name.lower() for w in words)]
    return found or [p for w in words for p in sorted(TEXTS.glob(f"*{w}*"))]


def window(path: Path, first: int, last: int, cache: dict[Path, list[str]]) -> str:
    lines = cache.setdefault(path, path.read_text(encoding="utf-8", errors="replace").splitlines())
    return letters("\n".join(lines[max(first - 1 - MARGIN, 0): last + MARGIN]))


def fragments(cell: str) -> list[str]:
    """Each run of the source's own words in a row: what stands inside its quotation marks, split where words are left out."""
    quoted = re.findall(r'"([^"]+)"', cell)
    parts = [part for q in quoted for part in re.split(r"…|\.\.\.|\[[^\]]*\]", q)]
    return [p for p in (letters(part) for part in parts) if len(p) >= 12]


def spans_of(where: str) -> list[tuple[int, int]]:
    return [(int(a), int(b)) if a else (int(c), int(c)) for a, b, c in RANGE.findall(re.sub(r'"[^"]*"', " ", where))]


def unfound(label: str, words: str, candidates: list[Path], where: str, cache: dict[Path, list[str]]) -> list[str]:
    """A `look` line where the quoted words are not at the cited lines of any candidate file."""
    spans = spans_of(where)
    if not candidates or not spans:
        return [f"look  {label}: no file or no lines to test in \"{where[:60]}\""]
    held = [window(p, a, b, cache) for p in dict.fromkeys(candidates) for a, b in spans]
    missing = [f for f in fragments(words) if not any(f in text for text in held)]
    return [f"look  {label}: not found at its lines, for the checker: \"{missing[0][:50]}\" ({where[:50]})"] if missing else []


def not_held(cell: str) -> bool:
    return not cell.strip() or cell.strip(' "').lower().startswith("not held")


def quote_lines(folder: Path) -> list[str]:
    research = (folder / "Research.md").read_text(encoding="utf-8")
    files = source_files(research)
    every = [p for found in files.values() for p in found]
    cache: dict[Path, list[str]] = {}
    out: list[str] = []
    for row in table_after(research, "Rows")[1:]:
        if len(row) < 5 or not ROW_ID.fullmatch(row[0]):
            continue
        where = row[4]
        candidates = [p for sid in SOURCE_ID.findall(where) for p in files.get(sid, [])]
        candidates += [p for name in PATH.findall(where) for p in resolve(name)] + named_files(where, every)
        out += unfound(row[0], row[1], candidates, where, cache)
    offered = table_after(research, "Quotes offered")
    at = column(offered[0], "original") if offered else None
    for n, row in enumerate(offered[1:], 1):
        cell = row[at] if at is not None and at < len(row) else ""
        if not not_held(cell):
            out += unfound(f"quote {n}'s original", cell, [p for name in PATH.findall(cell) for p in resolve(name)], cell, cache)
    return out


def own_source_lines(research: str) -> list[str]:
    """Each of their own sources in Sources held with no core rows (Focus.md, Their own weight)."""
    held = table_after(research, "Sources held")
    whose = column(held[0], "whose") if held else None
    if whose is None:
        return []
    own = [row[0] for row in held[1:] if whose < len(row) and OWN.match(row[whose]) and SOURCE_ID.fullmatch(row[0])]
    cored = {sid for row in table_after(research, "Core of their own sources")[1:] if row and ROW_ID.search(row[-1]) for sid in SOURCE_ID.findall(row[0])}
    return [f"core  source {sid} is their own and has no core rows (Focus.md, Their own weight)" for sid in own if sid not in cored]


def rendered_lines(folder: Path) -> list[str]:
    """Each quote whose Rendered from does not fit its original (standard/rigor.md, Quotes)."""
    quotes = table_after((folder / "Evidence.md").read_text(encoding="utf-8"), "Quotes")
    if len(quotes) < 2:
        return []
    said_at, original_at = column(quotes[0], "rendered from"), column(quotes[0], "original")
    if said_at is None or original_at is None:
        return ["quote the Quotes table has no Rendered from or original column (templates/Evidence.md)"]
    out: list[str] = []
    for row in quotes[1:]:
        said = row[said_at].lower() if said_at < len(row) else ""
        held = not not_held(row[original_at] if original_at < len(row) else "")
        if not said:
            out.append(f"quote {row[0][:50]}: Rendered from is empty")
        elif "printed" in said and held:
            out.append(f"quote {row[0][:50]}: rendered from the printed English, though its original is given (standard/rigor.md, Quotes)")
        elif "printed" not in said and not held:
            out.append(f"quote {row[0][:50]}: rendered from {said}, but no original is given")
    return out


def date_lines(folder: Path) -> list[str]:
    """Each year the Dates table works out as "about" that the brief tells without it (standard/rigor.md, Dates)."""
    dates = table_after((folder / "Research.md").read_text(encoding="utf-8"), "Dates")
    kind, wording = (column(dates[0], "worked out"), column(dates[0], "wording")) if dates else (None, None)
    if kind is None or wording is None:
        return []
    years = {y for row in dates[1:] if max(kind, wording) < len(row) and row[kind].lower().startswith("worked") for y in ABOUT.findall(row[wording])}
    text = " ".join(t for _, t in check_brief.parts_of(folder)[1])
    out: list[str] = []
    for year in sorted(years):
        for found in re.finditer(rf"(?<![\w.,]){year}(?!\w|[.,]\d)", text):
            before = re.findall(r"[A-Za-z]+", text[max(found.start() - 12, 0): found.start()])
            if not before or before[-1].lower() != "about":
                out.append(f'date  {year} is told without "about": the old sources only let it be worked out (standard/rigor.md, Dates)')
                break
    return out


def whole_sentences(text: str) -> list[str]:
    """The brief's sentences, with a quotation that runs over several kept as one."""
    out: list[str] = []
    for sentence in check_brief.sentences(text):
        if out and len(re.findall(r'["“”]', out[-1])) % 2:
            out[-1] += " " + sentence
        else:
            out.append(sentence)
    return out


def evidence_lines(folder: Path) -> list[str]:
    rows = table_after((folder / "Evidence.md").read_text(encoding="utf-8"), None)[1:]
    opens = [(row[3], letters(row[3])[:25]) for row in rows if len(row) > 3 and letters(row[3])]
    sentences = [s for _, text in check_brief.parts_of(folder)[1] for s in whole_sentences(text)]
    whole = letters(" ".join(sentences))
    out = [f"evidence a row with no sentence: {shown[:60]}" for shown, key in opens if key not in whole]
    return out + [
        f"evidence no row for the sentence: {sentence[:60]}"
        for sentence in sentences
        if not any(key in letters(sentence) for _, key in opens)
    ]


def site_lines(folder: Path) -> list[str]:
    return [
        f"site  {label}: \"{found.group(0)}\" in: {sentence[:60]}"
        for label, text in check_brief.parts_of(folder)[1]
        for sentence in check_brief.sentences(text)
        if (found := SITE.search(sentence))
    ]


def source_lines(folder: Path) -> list[str]:
    research = (folder / "Research.md").read_text(encoding="utf-8")
    of_row = {row[0]: set(SOURCE_ID.findall(row[4])) for row in table_after(research, "Rows")[1:] if len(row) > 4}
    evidence = table_after((folder / "Evidence.md").read_text(encoding="utf-8"), None)[1:]
    used = {sid for row in evidence if len(row) > 4 for rid in ROW_ID.findall(row[4]) for sid in of_row.get(rid, ())}
    handover = (folder / "Card-Handover.md").read_text(encoding="utf-8")
    listed = {sid for row in table_after(handover, "Sources this brief stands on")[1:] for sid in SOURCE_ID.findall(row[0])}
    if not listed:
        return ["look  the handover's sources carry no source ids, so they are not compared"]
    return [f"source {sid} is used by the brief and missing from the handover" for sid in sorted(used - listed)] + [
        f"source {sid} is in the handover and no sentence stands on it" for sid in sorted(listed - used)
    ]


def told_rows(evidence: Path) -> set[str]:
    return {rid for row in table_after(evidence.read_text(encoding="utf-8"), None)[1:] if len(row) > 4 for rid in ROW_ID.findall(row[4])}


def left_lines(folder: Path) -> list[str]:
    """Each row told in the checked brief and not told now: the recheck weighs it (Length.md, bar 27, 28)."""
    then = folder / "checked" / "Evidence.md"
    if not then.exists():
        return []
    gone = told_rows(then) - told_rows(folder / "Evidence.md")
    return [
        f"look  row {rid} was told in the checked brief and is not told now: out by weight, or cut for length (bar 27, 28)"
        for rid in sorted(gone, key=lambda r: int(r[1:]))
    ]


def core_lines(folder: Path) -> list[str]:
    """Each core row of their own sources that no sentence of the brief stands on."""
    research = (folder / "Research.md").read_text(encoding="utf-8")
    core = {rid for row in table_after(research, "Core of their own sources")[1:] if row for rid in ROW_ID.findall(row[-1])}
    told = told_rows(folder / "Evidence.md")
    handover = (folder / "Card-Handover.md").read_text(encoding="utf-8")
    sent = {rid for row in table_after(handover, "Told elsewhere")[1:] if len(row) > 1 for rid in ROW_ID.findall(row[1])}
    return [
        f"look  core row {rid} is not told: weigh its leaving (bar 27, 28)" if rid in sent
        else f"core  core row {rid} is not told and has no home under Told elsewhere (bar 29)"
        for rid in sorted(core - told, key=lambda r: int(r[1:]))
    ]


def came_lines(research: str) -> list[str]:
    """What later witnesses carried on and used, heaviest first (Focus.md, Their own weight)."""
    if any(any(row) for row in table_after(research, "What came of them")[1:]):
        return []
    return ["came  Research.md lists nothing under What came of them: what later witnesses carried on and used, heaviest first (Focus.md)"]


def run(folder: Path, research_only: bool = False) -> list[str]:
    if not (folder / "Research.md").exists():
        return ["evidence Research.md is not written"]
    research = (folder / "Research.md").read_text(encoding="utf-8")
    lines = quote_lines(folder) + own_source_lines(research) + came_lines(research)
    if research_only:
        return lines
    if not (folder / "Evidence.md").exists():
        return lines + ["evidence Evidence.md is not written"]
    lines += evidence_lines(folder) + site_lines(folder) + rendered_lines(folder) + date_lines(folder) + left_lines(folder)
    return lines + (source_lines(folder) + core_lines(folder) if (folder / "Card-Handover.md").exists() else [])


def main(argv: list[str]) -> int:
    research_only = argv[1:2] == ["--research"]
    argv = [argv[0], *argv[1 + research_only:]]
    if len(argv) != 2:
        print(__doc__)
        return 2
    lines = run(Path(argv[1]), research_only)
    print("\n".join(lines) if lines else "the record is in step")
    return 1 if any(not line.startswith("look") for line in lines) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
