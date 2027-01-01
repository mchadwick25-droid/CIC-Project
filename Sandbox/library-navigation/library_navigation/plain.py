"""Divisions of a plain-text file, read from its own numbered headings.

Every line that could head a division becomes a candidate with the numbers it
might print. For each kind of division (book, chapter, letter ...) the best
consecutive sequence through the candidates is found; a candidate outside a
sequence is not a division. Contents lists, page headings and citations are
told from headings by their spacing, repetition and the sentence they cut."""
from __future__ import annotations

import re
import statistics
from bisect import bisect_left
from collections import Counter, defaultdict
from dataclasses import dataclass, field

from . import vocab
from .numerals import fold, readings

LINE_LIMIT = 160
MAX_STEP = 8
STEP_COST = 0.35
RESTART_COST = 1.5
FREE_RESTART_COST = 0.1
MIN_QUALITY = 0.35
DENSE_WORDS = 60
DENSE_MIN = 4
RELATED = {"dan": "swe", "nor": "swe", "isl": "swe", "ces": "pol", "slk": "pol", "chu": "rus", "ukr": "rus", "bel": "rus",
           "srp": "rus", "gmh": "deu", "gml": "deu", "enm": "eng", "glg": "por", "oci": "fra", "pro": "fra", "cat": "spa"}

_LETTER = r"[^\W\d_]"
_FIRST = re.compile(r"^[^\w§\[(]{0,6}(?P<lead>[\[(]\s?)?(?P<body>[\w§].*)$")
_KW_NUM = re.compile(
    rf"^(?P<kw>{_LETTER}{{2,16}})(?:\s?[.,:;]{{1,2}}\s*|\s+)(?:(?:the|la|le|der|den|n[o°º]\.?)\s+)?(?P<num>[^\s.,:;)(—–\-\]]{{1,20}}(?:-{_LETTER}{{3,14}})?)(?P<rest>.*)$", re.I)
_NUM_KW = re.compile(
    rf"^(?:(?:the|das|der|die|le|la|den|het)\s+)?(?P<num>[^\s.,:;)(—–]{{1,24}})(?P<dot>[.)]?)\s*(?P<kw>{_LETTER}{{4,16}}|(?:art|cap|kap)(?=[.:]))(?P<rest>.*)$", re.I)
_SPACED = re.compile(rf"^(?:{_LETTER}{{1,3}}[ .]+){{3,}}")
_BARE = re.compile(r"^[^\w]{0,3}(?P<num>[IVXLCDMlLYHUTÍÌ1!|]{1,12}|\d{1,4})\s?[.):]?[^\w]{0,3}$")
_NUM_TITLE = re.compile(r"^(?P<num>[IVXLCDMYHUl]{1,12}|\d{1,3})\s?[.):]\s*[-—–]?\s*(?P<rest>[^\W\d_a-zà-ÿа-яα-ω].{2,})$")
_PARA_SIGN = re.compile(r"^(?:§|\$)\s?[.,]?\s?(?P<num>[0-9IVXLClO]{1,5})(?P<rest>(?:[\s.,:;)—–-].*)?)$")
_BRACKET = re.compile(r"^(?P<num>\d{1,4})\](?P<rest>.*)$")
_CITE_REST = re.compile(r"^[\s.,:;)\]]*(?:\d|(?:v|vv|ver|vers|verse|c|cap|p|pp|pag|et|and|und|y|e|fol|f|ff|seq|sq|sqq|n|not|l|lib|art|qu|q|dist|§|ibid|ad|of|de|di|von|der|des|du|in|to)\b[\s.])", re.I)
_CITE_LOCUS = re.compile(r"^[\s.,:;)\]]*(?:chap|ch|cap|sect|sec|lib|book|art|tit|kap|canon|can|quaest|quest|dist|epist|ep|hom|serm|ver|vol|tom)[a-z]{0,4}[\s.]+[\divxlc]", re.I)
_CITE_NOTE = re.compile(r"^\W*(?:see|ibid|cf|vid|vide|op|loc|p|pp|voir|siehe|vgl|s|confer|id|idem|comp|compare)\b", re.I)
_SIGLUM = re.compile(r"^(?:[A-Z]{1,4}|[A-Z][a-z]{0,3}\.?)\s?[:,;)]")
_PAGE_TAIL = re.compile(r"(?:[\s.·•…,_-]{2,}|\s)(?:(?:\d{1,4}\s?[-–—]\s?)?\d{1,4}|[ivxlc]{1,7})\W{0,3}$")
_TERMINAL = re.compile(r"[.?!:;”\"»’')\]*†‡—–\d]\s*$")
_PAGE_ONLY = re.compile(r"^[^\w]*(?:\d{1,4}|[ivxlc]{1,7})?[^\w]*$")
_LIST_WORD = re.compile(r"\b(?:page|pages|contents|pag|seite|blz|bladz|pagina|págs?)\b\W*\d*\W*$", re.I)
_LICENCE = re.compile(r"\bEND OF (?:THE |THIS )?PROJECT GUTENBERG|^\W*(?:start: )?full license\W*$", re.I)
_HEADER_KEY = re.compile(r"^[A-Z][A-Za-z ()/-]{1,40}:(?:\s|$)")


@dataclass
class Candidate:
    line: int
    kind: str
    lang: str
    word: str
    values: tuple
    quality: float
    rest: str
    flow: bool
    paged: bool
    style: str = ""


@dataclass
class Item:
    line: int
    kind: str
    value: int
    weight: float
    quality: float
    flow: bool
    run: int = 0
    word: str = ""
    rest: str = ""
    repeats: int = 0
    paged: bool = False


@dataclass
class Text:
    lines: list[str]
    start: int
    words: list[int]
    langs: list[str]
    zones: list[tuple[int, int]] = field(default_factory=list)

    def span(self, a: int, b: int) -> int:
        return self.words[b] - self.words[a]


def header_end(lines: list[str]) -> int:
    """Index of the first line after the library's prepended metadata block, 0 when there is none."""
    limit = min(len(lines), 400)
    keys = 0
    for i in range(limit):
        if _HEADER_KEY.match(lines[i]):
            keys += 1
        elif lines[i].strip() == "---" and keys >= 3:
            return i + 1
        elif keys == 0 and lines[i].strip() and i > 5:
            return 0
    if keys >= 3:
        i = 0
        while i < limit and (_HEADER_KEY.match(lines[i]) or lines[i][:1] in " \t" and lines[i].strip()):
            i += 1
        return i
    return 0


def prepare(raw: str, langs: list[str]) -> Text:
    lines = raw.split("\n")
    for i in range(len(lines) // 2, len(lines)):
        if _LICENCE.search(lines[i]):
            lines = lines[:i]
            break
    counts = [0] * (len(lines) + 1)
    total = 0
    for i, ln in enumerate(lines):
        total += len(ln.split())
        counts[i + 1] = total
    return Text(lines, header_end(lines), counts, langs)


def _neighbour(t: Text, i: int, step: int) -> str:
    j = i + step
    for _ in range(12):
        if not t.start <= j < len(t.lines):
            return ""
        s = t.lines[j].strip()
        if s and not _PAGE_ONLY.match(s):
            return s
        j += step
    return ""


def _first_letter(s: str) -> str:
    for c in s:
        if c.isalpha():
            return c
        if c.isdigit():
            return c
    return ""


def _flow(t: Text, i: int, rest: str) -> tuple[bool, bool, bool]:
    """(sentence runs across this line, blank before, blank after)."""
    before = i == 0 or not t.lines[i - 1].strip()
    after = i + 1 >= len(t.lines) or not t.lines[i + 1].strip()
    p, n = _neighbour(t, i, -1), _neighbour(t, i, 1)
    p_open = bool(p) and not _TERMINAL.search(p) and len(p) >= 45 and not p.isupper()
    n_open = _first_letter(n).islower()
    broken = (p_open and n_open) or (p.endswith(("-", "¬")) and n_open)
    if not rest.strip(" .,:;—–-*"):
        broken = broken or (n_open and len(n) >= 45 and not before)
    return broken, before, after


def _case(s: str) -> str:
    letters = [c for c in s if c.isalpha()]
    if not letters:
        return "-"
    up = sum(c.isupper() for c in letters) / len(letters)
    return "U" if up > 0.8 else ("T" if letters[0].isupper() else "l")


def _allowed(word: str, lang: str, langs: set[str], default: bool) -> bool:
    if not lang or lang in langs:
        return True
    if len(word) >= 6:
        return True
    return default and lang in ("eng", "lat") or lang == "lat"


def candidates(t: Text) -> list[Candidate]:
    langs = {RELATED.get(x, x) for x in t.langs} | set(t.langs)
    default = not t.langs or "eng" in langs
    out: list[Candidate] = []
    lines = t.lines
    for i in range(t.start, len(lines)):
        ln = lines[i]
        if len(ln) < 1:
            continue
        s = ln.strip()
        if not s:
            continue
        s = " ".join(s[:LINE_LIMIT].split()) if ("  " in s or len(s) > LINE_LIMIT or "\t" in s) else s
        m = _FIRST.match(s)
        if not m:
            continue
        body = m.group("body")
        c0 = body[0]
        found = None
        if c0.isalpha():
            if not c0.isupper() and not (c0 in "lixv" and len(s) < 40):
                if not c0.islower() or c0.isascii() or len(s) > 60:
                    continue
            text = body
            if _SPACED.match(text):
                text = _unspace(text)
            km = _KW_NUM.match(text)
            if km:
                hit = vocab.kind_of(km.group("kw"))
                if hit and _allowed(km.group("kw"), hit[1], langs, default):
                    found = _keyword(t, i, km.group("kw"), hit, km.group("num"), km.group("rest"), s)
            if not found:
                nm = _NUM_KW.match(text)
                if nm:
                    hit = vocab.kind_of(nm.group("kw"))
                    if hit and _allowed(nm.group("kw"), hit[1], langs, default) \
                            and nm.group("kw")[0].isupper() or hit and _case(nm.group("num")) != "l" and len(s) < 45:
                        found = _keyword(t, i, nm.group("kw"), hit, nm.group("num"), nm.group("rest"), s, leading=True)
        elif c0.isdigit():
            nm = _NUM_KW.match(body)
            if nm:
                hit = vocab.kind_of(nm.group("kw"))
                if hit and nm.group("kw")[0].isupper() and _allowed(nm.group("kw"), hit[1], langs, default) and len(s) < 90:
                    found = _keyword(t, i, nm.group("kw"), hit, nm.group("num"), nm.group("rest"), s, leading=True)
        elif c0 in "§$":
            pm = _PARA_SIGN.match(body)
            if pm:
                found = _signed(t, i, pm, "paragraph", s)
        if not found:
            if m.group("lead") and "[" in m.group("lead"):
                bm = _BRACKET.match(body)
                if bm:
                    found = _signed(t, i, bm, "bracket", s)
            if not found:
                found = _numeral(t, i, s, body)
        if found:
            out.append(found)
    return out


def _unspace(text: str) -> str:
    """'C H A P T E R I' and 'CAPI TV LO II' with the keyword closed up."""
    parts = text.split()
    joined = ""
    for k, p in enumerate(parts[:12]):
        joined += p.strip(".")
        if len(joined) >= 4 and k + 1 < len(parts) and vocab.WORDS.get(fold(joined)) and len(joined) >= 4:
            tail = "".join(parts[k + 1:]) if all(len(x) <= 3 for x in parts[k + 1:]) else " ".join(parts[k + 1:])
            return f"{joined} {tail}"
    return text


def _keyword(t: Text, i: int, word: str, hit, num: str, rest: str, line: str, leading: bool = False) -> Candidate | None:
    values = readings(num)
    if not values and (leading or len(fold(word)) < 4 or len(num) > 10):
        return None
    kind, lang, w = hit
    tail = rest.strip(" .,:;)]—–-*•'\"")
    case = _case(word)
    if case == "l":
        return None
    abbreviated = fold(word) in vocab.ABBREVIATIONS
    capitals = _case(tail) == "U" and sum(c.isalpha() for c in tail) >= 4
    if _CITE_REST.match(rest) and not capitals and not (tail.isdigit() and len(tail) < 4):
        return None
    if tail and _CITE_LOCUS.match(rest) and (_case(tail) != "U" or _PAGE_TAIL.search(line) or rest.lstrip()[:1] == ","):
        return None
    paged = bool(tail) and bool(_PAGE_TAIL.search(line))
    broken, before, after = _flow(t, i, rest)
    if not values and (broken or tail and _case(tail) != "U" or not before):
        return None
    q = 0.5
    if not tail:
        q += 0.25
    elif _case(tail) == "U":
        q += 0.15
    elif _first_letter(tail).isupper():
        q += 0.1 if len(line) < 100 else 0.0
    elif _first_letter(tail).islower():
        q -= 0.3
    if case == "U":
        q += 0.1
    if before:
        q += 0.1
    if after:
        q += 0.1
    if abbreviated and case != "U" and not before:
        q -= 0.15
    if broken:
        q -= 0.4
    if paged:
        q -= 0.3
    if leading and not num[0].isupper() and not num[0].isdigit():
        return None
    q *= w
    if q < MIN_QUALITY:
        return None
    return Candidate(i, kind, lang, fold(word), values, min(q, 1.0), rest, not broken, paged, case)


def _signed(t: Text, i: int, m, kind: str, line: str) -> Candidate | None:
    values = readings(m.group("num"))
    rest = m.group("rest") or ""
    if not values or _CITE_REST.match(rest):
        return None
    broken, before, after = _flow(t, i, rest or "x")
    q = 0.65 + 0.15 * before + (0.1 if _first_letter(rest).isupper() else -0.2 if rest.strip() else 0.05) - 0.45 * broken
    p = _neighbour(t, i, -1)
    if p and not _TERMINAL.search(p) and len(p) >= 45:
        q -= 0.25
    paged = bool(rest.strip()) and bool(_PAGE_TAIL.search(line)) and len(line) < 90
    if q < MIN_QUALITY:
        return None
    return Candidate(i, kind, "", "§" if kind == "paragraph" else "[", values, min(q, 1.0), rest, not broken, paged, "")


def _numeral(t: Text, i: int, s: str, body: str) -> Candidate | None:
    m = _BARE.match(s)
    if m:
        values = readings(m.group("num"))
        if not values:
            return None
        broken, before, after = _flow(t, i, "")
        if not (before and after):
            return None
        p = _neighbour(t, i, -1)
        open_before = bool(p) and not _TERMINAL.search(p) and len(p) >= 45
        q = 0.75 - 0.5 * broken - 0.2 * open_before + 0.15 * _first_letter(_neighbour(t, i, 1)).isupper()
        if q < MIN_QUALITY:
            return None
        kind = "bare-arabic" if m.group("num").isdigit() else "bare-roman"
        return Candidate(i, kind, "", "", values, q, "", not broken, False, "")
    m = _NUM_TITLE.match(body)
    if not m:
        return None
    values = readings(m.group("num"))
    if not values or values[0][1] < 0.6:
        return None
    rest = m.group("rest")
    if s.startswith(("(", "[")):
        return None
    if _SIGLUM.match(rest) or _CITE_NOTE.match(rest) or _CITE_REST.match(rest):
        return None
    broken, before, after = _flow(t, i, rest)
    p = _neighbour(t, i, -1)
    open_before = bool(p) and not _TERMINAL.search(p) and len(p) >= 45
    paged = bool(_PAGE_TAIL.search(s)) and len(s) < 100
    q = 0.45 + 0.2 * before + 0.1 * after + 0.15 * (_case(rest) == "U") - 0.4 * broken - 0.25 * open_before - 0.1 * paged
    if q < MIN_QUALITY:
        return None
    short = (after and len(s) < 90) or _case(rest) == "U"
    base = "title" if short else "text"
    script = "arabic" if m.group("num")[0].isdigit() else "roman"
    return Candidate(i, f"{base}-{script}", "", "", values, min(q, 1.0), rest, not broken, paged, "")


def _dense_lists(t: Text, cands: list[Candidate]) -> set[int]:
    """Candidates that stand in a contents list: packed close together, with
    most of their numbers printed again elsewhere at reading distance."""
    drop: set[int] = set()
    if len(cands) < DENSE_MIN + 1:
        return drop
    clusters, cur = [], [0]
    for k in range(1, len(cands)):
        restart = len(cur) >= DENSE_MIN and cands[k].values[0][0] <= cands[cur[0]].values[0][0] and not cands[k].paged
        if t.span(cands[k - 1].line, cands[k].line) < DENSE_WORDS and not restart:
            cur.append(k)
        else:
            clusters.append(cur)
            cur = [k]
    clusters.append(cur)
    dense = [c for c in clusters if len(c) >= DENSE_MIN and sum(1 for k in c if cands[k].quality >= MIN_QUALITY) >= DENSE_MIN]
    if not dense:
        return drop
    inside = {k for c in dense for k in c}
    outside = Counter(c.values[0][0] for k, c in enumerate(cands) if k not in inside)
    for c in dense:
        vals = {cands[k].values[0][0] for k in c}
        paged = sum(cands[k].paged for k in c) / len(c)
        shared = sum(1 for v in vals if outside.get(v)) / len(vals)
        if len(vals) >= 3 and (shared >= 0.5 or paged >= 0.5):
            drop.update(c)
            t.zones.append((cands[c[0]].line, cands[c[-1]].line))
    return drop


def demote_page_headings(cands: list[Candidate]) -> None:
    """A heading whose words after the number come back under other numbers, or
    many times over, is the line printed at the top of a page."""
    keys = [re.sub(r"[\W\d_]+", "", fold(c.rest)) for c in cands]
    values = defaultdict(set)
    for c, k in zip(cands, keys):
        if len(k) >= 5 and c.values:
            values[k].add(c.values[0][0])
    counts = Counter(k for k in keys if len(k) >= 5)
    full = sum(1 for c in cands if c.word not in vocab.ABBREVIATIONS and c.quality >= 0.85)
    for c, k in zip(cands, keys):
        if c.paged and c.word in vocab.ABBREVIATIONS and full >= 5:
            c.quality *= 0.5
        elif len(k) >= 5 and (counts[k] >= 4 and (c.paged or counts[k] >= 6)) and len(values[k]) >= 1:
            c.quality *= 0.5


def fill_gaps(run: list[Item], unread: list[Candidate], pool: list[Candidate]) -> list[Item]:
    """Headings whose numeral the scan spoiled, placed where the sequence has a hole for them."""
    out = [run[0]]
    for b in run[1:]:
        a = out[-1]
        missing = list(range(a.value + 1, b.value))
        if missing:
            taken = {a.line, b.line}
            between = [c for c in unread if a.line < c.line < b.line]
            between += [c for c in pool if a.line < c.line < b.line and c.quality >= 0.7 and c.line not in taken and c.word in (a.word, b.word)
                        and all(v != a.value and v != b.value for v, w in c.values if w >= 1)]
            between.sort(key=lambda c: c.line)
            if len(between) == len(missing):
                for v, c in zip(missing, between):
                    out.append(Item(c.line, c.kind, v, 0.3, c.quality, c.flow, word=c.word, rest=c.rest, paged=c.paged))
        out.append(b)
    return out


def best_sequence(cands: list[Candidate], parents: list[int]) -> list[Item]:
    """The consecutive numbering that explains the candidates best."""
    nodes: list[tuple[int, int, float]] = []
    score: list[float] = []
    back: list[int] = []
    best: dict[int, int] = {}
    best_any = -1
    snapshot = -1
    pi = 0
    for ci, c in enumerate(cands):
        while pi < len(parents) and parents[pi] <= c.line:
            snapshot = best_any
            pi += 1
        fresh = []
        for v, w in c.values:
            gain = w * c.quality
            s, b = gain - min(0.15 * (v - 1), 1.2), -1
            for g in range(1, MAX_STEP + 1):
                j = best.get(v - g, -1)
                if j >= 0:
                    cand = score[j] + gain - STEP_COST * (g - 1)
                    if cand > s:
                        s, b = cand, j
            if v <= 3:
                late = 0.5 * (v - 1)
                if snapshot >= 0 and score[snapshot] + gain - FREE_RESTART_COST - late > s:
                    s, b = score[snapshot] + gain - FREE_RESTART_COST - late, snapshot
                if best_any >= 0 and score[best_any] + gain - RESTART_COST - late > s:
                    s, b = score[best_any] + gain - RESTART_COST - late, best_any
            fresh.append((ci, v, w, s, b))
        for ci_, v, w, s, b in fresh:
            nodes.append((ci_, v, w))
            score.append(s)
            back.append(b)
            k = len(nodes) - 1
            if v not in best or s > score[best[v]]:
                best[v] = k
        for k in range(len(nodes) - len(fresh), len(nodes)):
            if best_any < 0 or score[k] > score[best_any]:
                best_any = k
    chain = []
    k = best_any
    while k >= 0:
        chain.append(nodes[k])
        k = back[k]
    chain.reverse()
    items = []
    prev = -1
    for n, (ci, v, w) in enumerate(chain):
        c = cands[ci]
        for e in range(prev + 1, ci):
            other = cands[e]
            ow = dict(other.values).get(v)
            if ow and other.flow and other.quality >= 0.55 and other.quality >= 0.75 * c.quality and not other.paged:
                if n == 0 or v != 1 or t_between(parents, cands[prev].line if prev >= 0 else -1, other.line, c.line):
                    ci, c, w = e, other, ow
                    break
        items.append(Item(c.line, c.kind, v, w, c.quality, c.flow, word=c.word, rest=c.rest, paged=c.paged))
        prev = ci
    return items


def t_between(parents: list[int], prev_line: int, early: int, chosen: int) -> bool:
    """True when no parent division starts between the earlier line and the chosen one."""
    return bisect_left(parents, early + 1) == bisect_left(parents, chosen + 1)


def _runs(items: list[Item]) -> list[list[Item]]:
    runs: list[list[Item]] = []
    for it in items:
        if runs and it.value > runs[-1][-1].value:
            runs[-1].append(it)
        else:
            runs.append([it])
    return runs


def _run_words(t: Text, run: list[Item]) -> float:
    spans = [t.span(a.line, b.line) for a, b in zip(run, run[1:])]
    return statistics.median(spans) if spans else 0.0


def _drop_contents_runs(t: Text, runs: list[list[Item]]) -> tuple[list[list[Item]], bool]:
    keep, dropped = [], False
    stats = [(_run_words(t, r), {i.value for i in r}) for r in runs]
    for k, r in enumerate(runs):
        words, vals = stats[k]
        toc = False
        if len(r) >= 2:
            for j, (w2, v2) in enumerate(stats):
                if j != k and len(runs[j]) >= 2 and words < (0.2 if len(runs[j]) >= 3 else 0.05) * w2 \
                        and len(vals & v2) >= 0.5 * min(len(vals), len(v2)):
                    toc = True
            if sum(i.paged for i in r) >= 0.6 * len(r) and words < 40:
                toc = True
        if toc:
            dropped = True
            t.zones.append((r[0].line, r[-1].line))
        else:
            keep.append(r)
    return keep, dropped


@dataclass
class Family:
    kind: str
    label: str
    items: list[Item]
    gaps: list[tuple[int, int, int]]
    stats: dict


def _gaps(runs: list[list[Item]]) -> list[tuple[int, int, int]]:
    """(line of the item before the gap, first missing number, last missing number)."""
    out = []
    for r in runs:
        if r[0].value > 1:
            out.append((r[0].line, 1, r[0].value - 1))
        for a, b in zip(r, r[1:]):
            if b.value > a.value + 1:
                out.append((a.line, a.value + 1, b.value - 1))
    return out


NUMBER_KINDS = ("bare-roman", "bare-arabic", "title-roman", "title-arabic", "text-roman", "text-arabic", "paragraph", "bracket")


def _listed(t: Text, it: Item) -> bool:
    """The heading stands among page numbers, as an entry of a contents list does."""
    if it.paged:
        return True
    above = [s for j in range(it.line - 1, max(it.line - 8, t.start), -1) if (s := t.lines[j].strip())][:3]
    below = [s for j in range(it.line + 1, min(it.line + 8, len(t.lines))) if (s := t.lines[j].strip())][:3]
    near = above + below
    return any(_LIST_WORD.search(s) for s in near if len(s) <= 90)


def _runs_on(t: Text, it: Item) -> bool:
    """The line after a bare heading carries on a sentence, as under a page heading."""
    after = _neighbour(t, it.line, 1)
    rest = it.rest.strip(" .,:;—–-*")
    first = next((c for c in after if c.isalpha()), "")
    return (not rest or _case(rest) == "U") and len(after) >= 4 and first.islower()


def _weed(t: Text, runs: list[list[Item]], pool: list[Candidate]) -> list[list[Item]]:
    """Take out what does not look like its own family: contents entries, page headings and
    poor readings among sound headings. A sound candidate for the same number takes the place."""
    items = [i for r in runs for i in r]
    if len(items) < 3:
        return runs
    mean = statistics.mean(i.quality for i in items)
    listed = {id(i) for i in items if _listed(t, i)}
    flowing = {id(i) for i in items if _runs_on(t, i)}
    lead = t.span(t.start, len(t.lines)) * 0.12
    spans = {id(a): t.span(a.line, b.line) for a, b in zip(items, items[1:])}
    late = [v for i in items if (v := spans.get(id(i))) is not None and t.span(t.start, i.line) > lead]
    typical = statistics.median(late) if len(late) >= 3 else 1e9
    bad = set()
    for i in items:
        front = t.span(t.start, i.line) < lead and spans.get(id(i), 1e9) < min(120, 0.2 * typical)
        if front and len(late) < len(items) and (id(i) in listed or typical < 1e9 or len(late) >= 1):
            bad.add(id(i))
        elif id(i) in listed and len(listed) < 0.4 * len(items) and (i.paged or t.span(t.start, i.line) < lead):
            bad.add(id(i))
        elif id(i) in flowing and len(flowing) < 0.4 * len(items):
            bad.add(id(i))
        elif i.quality < 0.5 and mean >= 0.75:
            bad.add(id(i))
    if not bad:
        return runs
    out = []
    for r in runs:
        kept = []
        for k, i in enumerate(r):
            if id(i) not in bad:
                kept.append(i)
                continue
            after = kept[-1].line if kept else i.line
            until = r[k + 1].line if k + 1 < len(r) else after + 1
            for c in pool:
                w = dict(c.values).get(i.value) if after < c.line < until and c.line != i.line else None
                if w and c.flow and not c.paged and c.quality >= 0.7:
                    new = Item(c.line, c.kind, i.value, w, c.quality, c.flow, word=c.word, rest=c.rest)
                    if not _listed(t, new) and not _runs_on(t, new):
                        kept.append(new)
                        break
        if kept:
            out.append(kept)
    return out


def solve(t: Text, kind: str, label: str, cands: list[Candidate], parents: list[int]) -> Family | None:
    unread = [c for c in cands if not c.values]
    pool = [c for c in cands if c.values]
    if len(pool) < 2:
        return None
    demote_page_headings(pool)
    drop = _dense_lists(t, pool)
    pool = [c for k, c in enumerate(pool) if k not in drop]
    runs: list[list[Item]] = []
    for _ in range(3):
        items = best_sequence(pool, parents)
        runs, dropped = _drop_contents_runs(t, _runs(items))
        if not dropped:
            break
        pool = [c for c in pool if not any(a <= c.line <= b for a, b in t.zones)]
    numeric = kind in NUMBER_KINDS
    if not numeric:
        runs = _weed(t, runs, pool)
    least = 4 if numeric else 2
    total = sum(len(r) for r in runs)
    kept = []
    for r in runs:
        q = statistics.mean(i.quality for i in r)
        steps = [b.value - a.value for a, b in zip(r, r[1:])]
        regular = sum(1 for s in steps if s == 1) / len(steps) if steps else 0.0
        under = bool(parents) and _starts_under(parents, r)
        if len(r) >= 3 and regular >= 0.5 and (len(r) >= least or under and numeric):
            kept.append(r)
        elif len(r) == 2 and not numeric and q >= 0.8 and steps[0] == 1 and (r[0].value == 1 or kind in ("tome", "part", "book")):
            kept.append(r)
        elif len(r) <= 2 and not numeric and under and total >= 12 and r[0].value == 1 and q >= 0.75:
            kept.append(r)
    if not kept:
        return None
    if not numeric:
        kept = [fill_gaps(r, unread, pool) for r in kept]
    items = [i for r in kept for i in r]
    for n, r in enumerate(kept):
        for i in r:
            i.run = n
    seen = defaultdict(list)
    for c in pool:
        seen[c.values[0][0]].append(c.line)
    for k, it in enumerate(items):
        nxt = items[k + 1].line if k + 1 < len(items) else len(t.lines)
        ls = seen.get(it.value, [])
        it.repeats = bisect_left(ls, nxt) - bisect_left(ls, it.line + 1)
    spans = [t.span(a.line, b.line) for a, b in zip(items, items[1:])]
    med = statistics.median(spans) if spans else 0
    gaps = _gaps(kept)
    missing = sum(b - a + 1 for _, a, b in gaps)
    resets = sum(1 for r in kept[1:] if not _starts_under(parents, r))
    stats = {
        "n": len(items), "runs": len(kept), "resets": resets, "missing": missing,
        "quality": statistics.mean(i.quality for i in items),
        "flow": sum(i.flow for i in items) / len(items),
        "clean": sum(i.weight >= 1 for i in items) / len(items),
        "median_words": med,
        "paged": sum(i.paged for i in items) / len(items),
        "cv": (statistics.pstdev(spans) / statistics.mean(spans)) if spans and statistics.mean(spans) else 0.0,
    }
    if kind == "bracket" and _are_notes(t, items):
        return None
    if not _acceptable(kind, stats, numeric) or _in_a_margin(t, items):
        return None
    return Family(kind, label, items, gaps, stats)


_INLINE_NOTE = re.compile(r"\S ?\[\d{1,4}\]")


def _are_notes(t: Text, items: list[Item]) -> bool:
    """Bracketed numbers that the running text also carries are footnote marks."""
    inline = sum(1 for ln in t.lines if "[" in ln and _INLINE_NOTE.search(ln))
    return inline > 0.3 * len(items)


def _in_a_margin(t: Text, items: list[Item]) -> bool:
    """A short stretch at the very front or back of the file: an analysis or a table, not its divisions."""
    body = max(t.words[-1] - t.words[t.start], 1)
    first, last = t.span(t.start, items[0].line) / body, t.span(t.start, items[-1].line) / body
    return len(items) >= 4 and last - first < 0.1 and (last < 0.12 or first > 0.88)


def _starts_under(parents: list[int], run: list[Item]) -> bool:
    """A parent division opens shortly before the run's first item, or the run is the first under it."""
    return bool(parents) and bisect_left(parents, run[0].line + 1) > 0 and run[0].value == 1


def _acceptable(kind: str, s: dict, numeric: bool) -> bool:
    n = s["n"]
    if s["flow"] < 0.75 or s["median_words"] < 12:
        return False
    miss = s["missing"] / (n + s["missing"])
    if not numeric:
        if kind == "tome" and (n < 3 or s["median_words"] < 2000):
            return False
        if n <= 4 and (s["quality"] < 0.85 or kind in ("part", "book") and s["median_words"] < 300):
            return False
        if n <= 6 and s["median_words"] < 60 and s["quality"] < 0.8:
            return False
        return s["quality"] >= 0.55 and miss <= 0.5
    if s["resets"] > n / 6 or miss > 0.25 or s["clean"] < 0.6:
        return False
    if kind == "bare-roman":
        return s["quality"] >= 0.7 and s["median_words"] >= 60 and miss <= 0.15 and s["clean"] >= 0.7 and s["flow"] >= 0.9
    if kind == "bare-arabic":
        return (s["quality"] >= 0.85 and s["median_words"] >= 100 and s["cv"] >= 0.5 and s["flow"] >= 0.95 and n >= 8
                and miss <= 0.05 and s["clean"] >= 0.95)
    if kind == "title-roman":
        return n >= 5 and s["quality"] >= 0.65 and s["median_words"] >= 60 and miss <= 0.15 and s["flow"] >= 0.9
    if kind == "title-arabic":
        return (n >= 6 and s["quality"] >= 0.8 and s["resets"] <= n / 12 and s["median_words"] >= 100 and s["flow"] >= 0.95 and miss <= 0.1
                and s["clean"] >= 0.95)
    if kind == "text-roman":
        return n >= 6 and s["quality"] >= 0.55 and s["median_words"] >= 40 and s["flow"] >= 0.95 and miss <= 0.15
    if kind == "text-arabic":
        return n >= 12 and s["quality"] >= 0.6 and s["median_words"] >= 50 and s["flow"] >= 0.97 and miss <= 0.08
    if kind == "paragraph":
        return n >= 5 and s["quality"] >= 0.65 and s["median_words"] >= 30 and miss <= 0.2
    return n >= 8 and s["quality"] >= 0.6 and miss <= 0.1


def _language_groups(cands: list[Candidate]) -> list[tuple[str, list[Candidate]]]:
    """One group, or one per language where two languages number the same
    divisions side by side (a text printed with its translation)."""
    by = defaultdict(list)
    for c in cands:
        by[c.lang].append(c)
    big = [(k, v) for k, v in by.items() if sum(1 for c in v if c.quality >= 0.7) >= 4]
    if len(big) < 2:
        return [("", cands)]
    big.sort(key=lambda kv: -len(kv[1]))
    (a, ca), (b, cb) = big[0], big[1]
    va = {c.values[0][0] for c in ca if c.quality >= 0.7 and c.values}
    vb = {c.values[0][0] for c in cb if c.quality >= 0.7 and c.values}
    if len(va & vb) < 0.5 * min(len(va), len(vb)):
        return [("", cands)]
    return [(a, ca), (b, cb)]


def _contains(upper: Family, lower: Family) -> float:
    """Share of the lower family's restarts that a division of the upper one explains."""
    restarts = [(lower.items[k - 1].line, lower.items[k].line) for k in range(1, len(lower.items))
                if lower.items[k].value <= lower.items[k - 1].value]
    if not restarts:
        return 0.0
    ls = [i.line for i in upper.items]
    return sum(1 for a, b in restarts if bisect_left(ls, b + 1) > bisect_left(ls, a + 1)) / len(restarts)


def families(t: Text) -> list[Family]:
    cands = candidates(t)
    by: dict[str, list[Candidate]] = defaultdict(list)
    for c in cands:
        by[c.kind].append(c)
    found: list[Family] = []
    parents: list[int] = []
    for kind in sorted((k for k in by if k in vocab.RANK and k not in NUMBER_KINDS), key=vocab.RANK.get):
        if len(by[kind]) < 2:
            continue
        readable = [c for c in by[kind] if c.values]
        listed = _dense_lists(t, readable)
        pool = [c for k, c in enumerate(readable) if k not in listed] + [c for c in by[kind] if not c.values]
        pool.sort(key=lambda c: c.line)
        for lang, group in _language_groups(pool):
            fam = solve(t, kind, f"{kind}-{lang}" if lang else kind, group, parents)
            if fam:
                found.append(fam)
        parents = sorted({i.line for f in found for i in f.items})
    taken = set(parents)
    for kind in ("bare-roman", "title-roman", "text-roman", "paragraph", "bracket", "bare-arabic", "title-arabic", "text-arabic"):
        pool = [c for c in by.get(kind, []) if c.line not in taken]
        if len(pool) < 4:
            continue
        if any(f.kind in NUMBER_KINDS and f.kind.split("-")[-1] == kind.split("-")[-1] for f in found):
            continue
        fam = solve(t, kind, kind, pool, parents)
        if fam and not _marks_a_corner(t, fam, found):
            found.append(fam)
            parents = sorted(set(parents) | {i.line for i in fam.items})
    ranked = order(_drop_strays(found))
    above = missing_parents(t, ranked, by)
    return recount([above] + ranked if above else ranked)


def _drop_strays(found: list[Family]) -> list[Family]:
    """A family of two or three divisions that stands apart from a longer family of lower rank is a stray."""
    out = []
    for f in found:
        first = f.items[0].line
        larger = [g for g in found if g is not f and len(g.items) >= 3 * len(f.items)]
        if len(f.items) <= 3 and any(sum(i.line < first for i in g.items) >= 0.7 * len(g.items) for g in larger):
            continue
        out.append(f)
    return out


REACH = 60


def missing_parents(t: Text, found: list[Family], by: dict[str, list[Candidate]]) -> Family | None:
    """The division whose heading stands shortly before each fresh start of a numbering,
    too poorly printed to have been found alone."""
    if not found or found[0].kind in NUMBER_KINDS and len(found) > 1:
        return None
    top = found[0]
    starts = [top.items[0].line] + [b.line for a, b in zip(top.items, top.items[1:]) if b.run != a.run]
    if len(starts) < 3:
        return None
    best = None
    for kind in ("tome", "part", "book", "treatise", "section", "chapter"):
        if vocab.RANK[kind] >= vocab.RANK.get(top.kind, 99) or any(f.kind == kind for f in found):
            continue
        cands = [c for c in by.get(kind, []) if c.values]
        items, last = [], 0
        for s in starts:
            near = [(c, v, w) for c in cands if s - REACH <= c.line < s and t.span(c.line, s) < 400
                    for v, w in c.values if last < v <= last + 3 or (not items and v <= 12)]
            if near:
                c, v, w = max(near, key=lambda n: (n[2], n[0].quality, -n[0].line))
                items.append(Item(c.line, kind, v, w, max(c.quality, 0.7), True, word=c.word, rest=c.rest))
                last = v
        if len(items) >= 3 and len(items) >= 0.6 * len(starts) and (best is None or len(items) > len(best)):
            best = items
    if not best:
        return None
    spans = [t.span(a.line, b.line) for a, b in zip(best, best[1:])]
    gaps = _gaps([best])
    stats = {"n": len(best), "runs": 1, "resets": 0, "missing": sum(b - a + 1 for _, a, b in gaps), "quality": 0.8, "flow": 1.0,
             "clean": sum(i.weight >= 1 for i in best) / len(best), "median_words": statistics.median(spans), "cv": 0.0}
    return Family(best[0].kind, best[0].kind, best, gaps, stats)


def recount(found: list[Family]) -> list[Family]:
    """Restarts that no division above explains, counted once the order is known; enumerated
    points that mark only a corner of the file are left out."""
    out: list[Family] = []
    for f in found:
        above = sorted(i.line for g in out for i in g.items)
        firsts = [(f.items[k - 1].line, f.items[k].line) for k in range(1, len(f.items))
                  if f.items[k].run != f.items[k - 1].run]
        f.stats["resets"] = sum(1 for a, b in firsts if bisect_left(above, b + 1) == bisect_left(above, a + 1))
        out.append(f)
    return out


def _marks_a_corner(t: Text, f: Family, others: list[Family]) -> bool:
    if not f.kind.startswith("text-"):
        return False
    span = f.stats["median_words"] * f.stats["n"]
    if span >= 0.4 * max(t.words[-1] - t.words[t.start], 1):
        return False
    tops = [i.line for g in others for i in g.items]
    if len(tops) < 3:
        return True
    lines = [i.line for i in f.items]
    tops = sorted(set(tops)) + [len(t.lines)]
    held = sum(1 for a, b in zip(tops, tops[1:]) if bisect_left(lines, b) > bisect_left(lines, a))
    return held < 0.4 * (len(tops) - 1)


def order(found: list[Family]) -> list[Family]:
    """Families from the outermost division to the innermost."""
    out = list(found)
    for _ in range(len(out)):
        for k in range(len(out) - 1):
            a, b = out[k], out[k + 1]
            if _contains(b, a) >= 0.8 and _contains(a, b) < 0.5:
                out[k], out[k + 1] = b, a
    return out
