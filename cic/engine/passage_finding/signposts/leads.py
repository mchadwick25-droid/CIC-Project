"""Primary citations read out of a scholar's pages.

A lead is one citation of a primary work ("Ep. 55. 3", "De Laps. 15",
"Pont. Vit. 9", "Ep. LV, 8") found on a line of a vendored scholarship file,
with the scholar's own lines around it. Reading is by pattern over the raw
lines, never by guess: a number the OCR has garbled beyond the repair below is
kept as a lead with status "unreadable", so it is counted and logged.

Number repair: a token that mixes digits with the letters l, I, o, O (the
common OCR confusions for 1 and 0) is read with those letters as digits and
the lead carries ocr_repaired=True. A token of letters only ("lo", "ii") is
not read.
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field

ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
_OCR_DIGIT = str.maketrans({"l": "1", "I": "1", "o": "0", "O": "0"})
_NUM_TOKEN = re.compile(r"[0-9lIoO]{1,3}(?![A-Za-z])")
_ROMAN_TOKEN = re.compile(r"(?:[IVXLC]\s?){1,7}(?![a-z])")

# Work forms, most specific first. Each pattern matches the work's name as the
# scholars print it (with the OCR variants seen in the files) and is followed
# by the numbers. Keys name the work in resolve.WORKS.
WORK_FORMS: tuple[tuple[str, str], ...] = (
    ("pontius_vita", r"Pont\.?\s+Vi[tfi]\.?|Vita\s+Cypr\w*\.?|\bVit\.(?=\s*[\dlIoO])"),
    ("acta_proconsularia", r"Act(?:a|\.)?\s+Proc\w*\.?"),
    ("de_lapsis", r"De\s+Lap(?:sis|si|s)\.?"),
    ("de_unitate", r"De\s+Unit(?:\.|ate)?(?:\s+Eccl\w*\.?)?"),
    ("de_mortalitate", r"De\s+Mort(?:\.|al\w*)"),
    ("de_opere", r"De\s+Op(?:ere|\.)?\s*(?:(?:et|&|6\^|\S{1,2})\s*El\w*\.?)?"),
    ("ad_donatum", r"Ad\s+Don(?:\.|at\w*\.?)"),
    ("ad_demetrianum", r"Ad\s+De[mt]\w{0,7}\.?"),
    ("de_habitu", r"De\s+Ha[bh]\w{0,3}\.?\s+Vir\w*\.?"),
    ("de_dominica", r"De\s+D\w{1,6}\.?\s+Or\w{1,4}\.?"),
    ("de_bono", r"De\s+Bono(?:\s+Pa\w*\.?)?"),
    ("de_zelo", r"De\s+Zel\w*\.?"),
    ("ad_fortunatum", r"Ad\s+For\w{2,6}\.?|De\s+Exh\w*\.?\s+Mart\w*\.?"),
    ("testimonia", r"Test(?:im\w*)?\.(?!\s+Proem)"),
    ("quod_idola", r"Quod\s+Idol\w*\.?"),
    ("sententiae", r"Sentt?\.?(?:\s+Epp?(?:isc)?\w*\.?)?"),
)
# An author named just before "Ep."/"Epp." makes the letter someone else's.
OTHER_AUTHORS = r"(?:Aug|Hieron|Jerome|Basil|Dionys|Euseb|Ambros|Greg|Innoc|Leo|Tert|Hier|Optat|Firmil(?=\w*\s+ad))\w*\.?"
EPISTLE = re.compile(r"\b(Epp?)\.\s*")
# A bare "c. 17" names a chapter of the treatise last named a few lines above.
BARE_CHAPTER = re.compile(r"(?<![A-Za-z])c\.\s*(?=[\dlIoO])")
INHERIT_LINES = 6
_PRECEDING_AUTHOR = re.compile(OTHER_AUTHORS + r"[\s,]*$")


@dataclass
class Lead:
    lead_id: str
    scholar: str
    scholar_file: str
    scholar_locus: str
    line: int
    raw: str
    work: str
    numbers: list[list[int]] = field(default_factory=list)
    ocr_repaired: bool = False
    inherited_work: bool = False
    status: str = "read"
    reason: str = ""
    context: str = ""

    def to_json(self) -> dict:
        return asdict(self)


def roman(token: str) -> int | None:
    token = token.replace(" ", "")
    if not token or any(c not in ROMAN for c in token):
        return None
    total = 0
    for i, c in enumerate(token):
        v = ROMAN[c]
        total += -v if i + 1 < len(token) and ROMAN[token[i + 1]] > v else v
    return total


def arabic(token: str) -> tuple[int | None, bool]:
    if token.isdigit():
        return int(token), False
    if token in ("I", "l"):
        return 1, True
    if any(c.isdigit() for c in token):
        repaired = token.translate(_OCR_DIGIT)
        if repaired.isdigit():
            return int(repaired), True
    return None, False


def _token(tail: str, pos: int, style: str) -> tuple[int, int, str, bool] | None:
    """(value, end, kind, repaired) for the number at tail[pos:], or None."""
    if style == "roman":
        m = _ROMAN_TOKEN.match(tail, pos)
        if m and roman(m.group(0).strip()) is not None and m.group(0).strip():
            stripped = m.group(0).rstrip()
            return roman(stripped), pos + len(stripped), "roman", False
    m = _NUM_TOKEN.match(tail, pos)
    if m:
        value, fixed = arabic(m.group(0))
        if value is not None:
            return value, m.end(), "arabic", fixed
    if style != "roman":
        # A lone lower-case roman numeral ("i", "ii", "iv") after a full stop:
        # Benson's footnotes print book numbers this way, and the OCR reads a
        # section "1" as "i". Read as roman and marked repaired.
        m = re.compile(r"(i{1,3}|iv|v|vi{1,3})(?![A-Za-z])").match(tail, pos)
        if m and (not tail[:pos].strip() or tail[:pos].rstrip().endswith((".", ","))):
            return roman(m.group(0).upper()), m.end(), "lower_roman", True
    return None


def read_numbers(tail: str, style: str) -> tuple[list[tuple[int, str, str]], bool, bool]:
    """Numbers at the head of `tail`: (value, separator after it, kind).

    Returns (numbers, ocr_repaired, unreadable). Reading stops at the first
    token that is neither a number nor a separator, and after a ";" or ":"."""
    out: list[tuple[int, str, str]] = []
    repaired = False
    tail = re.sub(r"^[\s,]*(?:cc?\.|cap\.|§)\s*", "", tail)
    pos = len(tail) - len(tail.lstrip())
    first_pos = pos
    while pos < len(tail):
        got = _token(tail, pos, style)
        if got is None:
            break
        value, end, kind, fixed = got
        repaired |= fixed
        sep_m = re.match(r"\s*([.,;:–-])?\s*", tail[end:])
        sep = sep_m.group(1) or " "
        out.append((value, sep, kind))
        pos = end + sep_m.end()
        if sep in (";", ":", " "):
            break
    unreadable = not out and bool(re.match(r"[A-Za-z]{1,4}\b", tail[first_pos:]))
    return out, repaired, unreadable


def _expand(values: list[tuple[int, str, str]]) -> list[tuple[int, str, str]]:
    """'10-19' read as 10, 11, ... 19 (a range never longer than 40)."""
    out: list[tuple[int, str, str]] = []
    for i, (value, sep, kind) in enumerate(values):
        if out and out[-1][1] in ("-", "–") and value > out[-1][0] and value - out[-1][0] <= 40:
            low, _, low_kind = out.pop()
            out.extend((n, ",", low_kind) for n in range(low, value))
        out.append((value, sep, kind))
    return out


def group_epistle(numbers: list[tuple[int, str, str]], plural: bool, scholar_style: str) -> list[list[int]]:
    """[letter, section, ...] groups.

    Benson (arabic): "Ep. 55. 3, 4" is letter 55 sections 3 and 4; "Epp. 55,
    59" is two letters. Duchesne (roman): a roman number is a letter and the
    arabic numbers after it are its sections ("Ep. LV, 8"; "Ep. XLV,
    XLVIII" is two letters); with arabic numbers only ("Ep. 5, 6, 10-19")
    each number is a letter."""
    if not numbers:
        return []
    if scholar_style == "roman":
        if any(kind == "roman" for _, _, kind in numbers):
            groups: list[list[int]] = []
            for value, _, kind in numbers:
                if kind == "roman" or not groups:
                    groups.append([value])
                else:
                    groups[-1].append(value)
            return groups
        return [[value] for value, _, _ in _expand(numbers)]
    numbers = numbers if not plural else _expand(numbers)
    groups = [[numbers[0][0]]]
    joiner = numbers[0][1]
    for value, sep, _ in numbers[1:]:
        if plural and joiner in (",", "–", "-") and len(groups[-1]) == 1:
            groups.append([value])
        else:
            groups[-1].append(value)
        joiner = sep
    return groups


def _roman_style_epistle(tail: str) -> bool:
    return bool(re.match(r"\s*(?:[IVXLC]\s?){1,7}(?![a-z])", tail))


def find_leads(lines: list[str], first: int, last: int, scholar: str, scholar_file: str, locus: str,
               style: str, context_lines: int = 3) -> list[Lead]:
    """Leads on lines first..last (1-based, inclusive)."""
    leads: list[Lead] = []
    work_res = [(key, re.compile(r"(?<![A-Za-z])(?:" + pattern + r")")) for key, pattern in WORK_FORMS]
    for number in range(first, last + 1):
        text = lines[number - 1]
        flat = " ".join(text.split())
        found: list[tuple[int, int, str]] = []
        for m in EPISTLE.finditer(flat):
            found.append((m.start(), m.end(), "epistle" + ("s" if m.group(1) == "Epp" else "")))
        for key, pattern in work_res:
            for m in pattern.finditer(flat):
                if not any(s <= m.start() < e for s, e, _ in found):
                    found.append((m.start(), m.end(), key))
        for m in BARE_CHAPTER.finditer(flat):
            if not any(s <= m.start() < e + 3 for s, e, _ in found):
                found.append((m.start(), m.end(), "bare_chapter"))
        found.sort()
        for start, end, key in found:
            tail = flat[end:end + 40]
            numbers_style = style
            if key.startswith("epistle"):
                numbers_style = "roman" if style == "roman" and _roman_style_epistle(tail) else "arabic"
            elif style == "roman":
                numbers_style = "roman" if _roman_style_epistle(tail) else "arabic"
            numbers, repaired, unreadable = read_numbers(tail, numbers_style)
            raw = flat[start:end] + tail.split(";")[0][:30]
            lo, hi = max(1, number - context_lines), min(len(lines), number + context_lines)
            lead = Lead(lead_id=f"{scholar}:{number}:{start}", scholar=scholar, scholar_file=scholar_file,
                        scholar_locus=locus, line=number, raw=raw.strip(), work=key, ocr_repaired=repaired,
                        context="\n".join(lines[lo - 1:hi]))
            if key == "bare_chapter":
                named = [l for l in leads if l.work not in ("epistulae",) and not l.work.startswith("other:")
                         and not l.inherited_work and number - l.line <= INHERIT_LINES]
                if not named:
                    continue
                lead.work = named[-1].work
                lead.inherited_work = True
                lead.numbers = [[n for n, _, _ in _expand(numbers)]] if numbers else []
            elif key.startswith("epistle"):
                plural = key == "epistles"
                lead.work = "epistulae"
                before = flat[max(0, start - 20):start]
                author = _PRECEDING_AUTHOR.search(before)
                if author:
                    lead.work = "other:" + author.group(0).strip(" ,.")
                lead.numbers = group_epistle(numbers, plural, style)
            else:
                lead.numbers = [[n for n, _, _ in _expand(numbers)]] if numbers else []
            if not lead.numbers:
                lead.status = "unreadable" if unreadable or tail.strip() else "no_number"
                lead.reason = "no number could be read after the work's name" + (" (OCR)" if unreadable else "")
            leads.append(lead)
    return leads
