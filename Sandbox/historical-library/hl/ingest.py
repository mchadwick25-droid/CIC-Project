"""Turn one source file into a file row, sections and passages.

The source file is only read. Every passage is an address, [start, end) in
characters of the unchanged file plus that file's sha256, so it can be cut
again from the original and compared at any time, whatever software made it.
`clean(raw[start:end])` always reproduces the passage text.
"""
from __future__ import annotations

import hashlib
import html
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

TARGET_WORDS = 180
MAX_WORDS = 260
MIN_WORDS = 25
CHARS_PER_WORD_DENSE = 2.2  # scripts written without spaces

NOTE = re.compile(r"<note\b.*?</note\s*>", re.S | re.I)
TAG = re.compile(r"<[^>]*>", re.S)
HYPHEN = re.compile(r"(\w)[-\u00ad\u00ac]\s*\n\s*(\w)")
SPACES = re.compile(r"\s+")
CJK = re.compile(r"[\u3400-\u9fff\u3040-\u30ff]")
HEAD_WORD = re.compile(
    r"^\W*(chapter|chap\.?|book|homily|sermon|letter|epistle|psalm|canon|part|section|question|"
    r"caput|cap\.?|liber|lib\.?|epistola|epistula|sermo|homilia|cap[ií]tulo|libro|chapitre|livre|lettre|"
    r"kapitel|buch|brief|глава|[ivxlcdm]{1,7}\.)(\s|\W|$)", re.I)


@dataclass
class Section:
    path: str
    title: str
    start: int
    label: str = ""


@dataclass
class Passage:
    start: int
    end: int
    text: str
    section: int
    kind: str = "text"


@dataclass
class Parsed:
    file_id: str
    sha256: str
    meta: dict
    fmt: str
    sections: list[Section] = field(default_factory=list)
    passages: list[Passage] = field(default_factory=list)


def clean(raw: str, markup: bool) -> str:
    """The one text-cleaning rule: markup, notes and line-end hyphens out."""
    if markup:
        raw = NOTE.sub(" ", raw)
        raw = TAG.sub(" ", raw)
        raw = html.unescape(raw)
    raw = HYPHEN.sub(r"\1\2", raw)
    raw = unicodedata.normalize("NFC", raw)
    raw = SPACES.sub(" ", raw).strip()
    return re.sub(r"\s+([,;:.!?])", r"\1", raw) if markup else raw


def word_count(text: str) -> int:
    dense = len(CJK.findall(text))
    return len(text.split()) + int(dense / CHARS_PER_WORD_DENSE)


def split_header(raw: str) -> tuple[dict, int]:
    """Read the `Key: value` header the Library puts above each text."""
    m = re.search(r"^\s*(-{3,}|_{10,})\s*$", raw[:20000], re.M)
    if not m:
        return {}, 0
    if not raw[:m.start()].strip():
        n = re.search(r"^\s*(-{3,}|_{10,})\s*$", raw[m.end():m.end() + 20000], re.M)
        if not n:
            return {}, m.end()
        block, end = raw[m.end():m.end() + n.start()], m.end() + n.end()
    else:
        block, end = raw[:m.start()], m.end()
    meta, key = {}, None
    for line in block.splitlines():
        k = re.match(r"^\s*([A-Z][A-Za-z()' ]{2,24}):\s*(.*)$", line)
        if k:
            key = k.group(1).strip().lower()
            meta[key] = (meta.get(key, "") + " " + k.group(2)).strip()
        elif key and line.strip():
            meta[key] += " " + line.strip()
    return (meta, end) if "title" in meta else ({}, 0)


def _pack(blocks: list[tuple[int, int, int]], raw: str, markup: bool, out: list[Passage]) -> None:
    """Join short neighbouring paragraphs and cut long ones at sentence ends."""
    cur: list[int] = []
    words = 0
    sec = -1

    def flush():
        nonlocal cur, words
        if cur:
            text = clean(raw[cur[0]:cur[1]], markup)
            if text:
                out.append(Passage(cur[0], cur[1], text, sec))
        cur, words = [], 0

    for start, end, section in blocks:
        n = word_count(clean(raw[start:end], markup))
        if not n:
            continue
        if section != sec or (cur and words + n > MAX_WORDS) or words >= TARGET_WORDS:
            flush()
            sec = section
        if n > MAX_WORDS:
            flush()
            out.extend(Passage(a, b, clean(raw[a:b], markup), section)
                       for a, b in _cut(raw, start, end, markup))
            continue
        cur = [cur[0] if cur else start, end]
        words += n
    flush()


def _cut(raw: str, start: int, end: int, markup: bool):
    seg = raw[start:end]
    masked = seg
    if markup:
        for pat in (NOTE, TAG):
            masked = pat.sub(lambda m: "\0" * len(m.group()), masked)
    stops = [m.end() for m in re.finditer(r"[.!?;:·։።。」][”’\"')\]]*[\s\0]", masked)]
    stops += [m.end() for m in re.finditer(r"[。；：]", masked)]
    stops = sorted(set(stops)) + [len(seg)]
    a = prev = 0
    for s in stops:
        if word_count(clean(seg[a:s], markup)) > MAX_WORDS and prev > a:
            yield start + a, start + prev
            a = prev
        prev = s
    while word_count(clean(seg[a:], markup)) > MAX_WORDS * 2:
        cut = seg.find("\n", a + 1500)
        if cut < 0 or cut >= len(seg) - 10:
            break
        yield start + a, start + cut
        a = cut
    yield start + a, end


def _thml(raw: str, body: int, p: Parsed) -> list[tuple[int, int, int]]:
    """CCEL ThML and EpiDoc TEI: sections are the edition's own divisions."""
    stack: list[tuple[str, str]] = []
    p.sections.append(Section("", "", body))
    blocks, open_at, opened, last, note = [], body, False, body, 0
    for m in re.finditer(r"<(/?)(div\d?|p|l|lb|ab|head|h\d|note)\b([^>]*)>", raw[body:], re.S | re.I):
        close, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        at, after = body + m.start(), body + m.end()
        if tag == "note":
            if not attrs.rstrip().endswith("/"):
                note += -1 if close else 1
            continue
        if note > 0 or tag in ("l", "lb"):
            continue
        blocks.append((open_at, at, len(p.sections) - 1))
        open_at = after
        if tag.startswith("div"):
            if close:
                if stack:
                    stack.pop()
            else:
                a = dict(re.findall(r'([\w:]+)="([^"]*)"', attrs))
                title = html.unescape(a.get("title") or "")
                if not title:
                    title = " ".join(x for x in (a.get("subtype") or a.get("type") or "", a.get("n") or "") if x)
                stack.append((a.get("id") or a.get("xml:id") or a.get("n") or str(len(p.sections)), title))
            p.sections.append(Section(
                " > ".join(t for _, t in stack if t),
                stack[-1][1] if stack else "", at, stack[-1][0] if stack else ""))
    blocks.append((open_at, len(raw), len(p.sections) - 1))
    return blocks


def _plain(raw: str, body: int, p: Parsed) -> list[tuple[int, int, int]]:
    """Scanned and typed text: paragraphs by blank line, headings by shape."""
    p.sections.append(Section("", "", body))
    paras = [(body + m.start(), body + m.end()) for m in re.finditer(r"(?:[^\n]*\S[^\n]*\n?)+", raw[body:])]
    key = lambda s: re.sub(r"[\W\d_]+", "", s).lower()
    seen: dict[str, int] = {}
    for a, b in paras:
        if b - a < 90:
            k = key(raw[a:b])
            seen[k] = seen.get(k, 0) + 1
    blocks: list[tuple[int, int, int]] = []
    open_end = False
    for a, b in paras:
        t = raw[a:b].strip()
        if len(t) < 90:
            k = key(t)
            letters = [c for c in t if c.isalpha()]
            if len(k) < 3 or seen.get(k, 0) >= 4 and not HEAD_WORD.match(t):
                continue
            caps = letters and sum(c.isupper() for c in letters) / len(letters) > 0.8
            if (HEAD_WORD.match(t) or caps) and len(letters) >= 4 and not open_end:
                title = clean(t, False)
                p.sections.append(Section(title, title, a))
                continue
        if open_end and blocks and re.match(r"[a-zà-ÿα-ωа-я]", t) and a - blocks[-1][1] < 400:
            s, _, sec = blocks[-1]
            if b - s < 1400:
                blocks[-1] = (s, b, sec)
                open_end = not re.search(r"[.!?:;»”\"']\W*$", t)
                continue
        blocks.append((a, b, len(p.sections) - 1))
        open_end = not re.search(r"[.!?:;»”\"']\W*$", t)
    return blocks


def parse(path: Path) -> Parsed:
    data = path.read_bytes()
    raw = data.decode("utf-8", errors="replace")
    sha = hashlib.sha256(data).hexdigest()
    markup = path.suffix == ".xml" or "<TEI" in raw[:20000]
    if path.suffix == ".xml":
        meta = {k.lower(): clean(v, True) for k, v in re.findall(r"<DC\.(\w+)[^>]*>(.*?)</DC\.\1>", raw, re.S)}
        body = raw.find("<ThML.body>")
        body = 0 if body < 0 else body + 11
        fmt = "thml"
    else:
        meta, body = split_header(raw)
        fmt = "tei" if markup else "plain"
        if markup:
            b = re.search(r"<body\b[^>]*>", raw)
            body = b.end() if b else body
    p = Parsed(path.stem, sha, meta, fmt)
    blocks = _thml(raw, body, p) if markup else _plain(raw, body, p)
    _pack(blocks, raw, markup, p.passages)
    return p
