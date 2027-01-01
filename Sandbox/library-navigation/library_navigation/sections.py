"""Sections of a file: a tree with stable references, titles as printed and line ranges."""
from __future__ import annotations

import hashlib
import re
from bisect import bisect_left
from dataclasses import dataclass, field

from . import contents, plain, vocab
from .numerals import fold

TITLE_LIMIT = 160
LABEL = {"bare-roman": "n", "bare-arabic": "n", "title-roman": "n", "title-arabic": "n", "text-roman": "p",
         "text-arabic": "p", "paragraph": "sec", "bracket": "p"}
_PAGE_AT_END = re.compile(r"\s\d{1,4}\W{0,3}$")
_YEAR_AT_END = re.compile(r"\b1\d{3}\W{0,3}$")
CONTENTS_SHARE = 0.4
CONTENTS_LEAST = 4
_BACK = {"index", "errata", "bibliography", "glossary", "contents", "notes", "appendix"}


@dataclass
class Section:
    ref: str
    level: int
    title: str
    start: int
    end: int
    words: int
    apparatus: bool = False
    sha1: str = ""
    repaired: bool = False


@dataclass
class Outline:
    method: str
    grade: str
    sections: list[Section] = field(default_factory=list)
    gaps: list = field(default_factory=list)
    evidence: dict = field(default_factory=dict)


def text_hash(lines: list[str], start: int, end: int) -> str:
    """sha1 of the first 200 characters of the range, case and punctuation ignored."""
    buf = ""
    for i in range(start, min(end + 1, len(lines))):
        buf += re.sub(r"[\W_]+", "", re.sub(r"<[^>]*>", "", lines[i])).lower()
        if len(buf) >= 200:
            break
    return hashlib.sha1(buf[:200].encode()).hexdigest()


def printed_title(t: plain.Text, item: plain.Item, stop: int) -> str:
    """The heading line, with the title lines that follow a heading that is only a number."""
    head = " ".join(t.lines[item.line].split())
    if len(head) > TITLE_LIMIT:
        head = head[:TITLE_LIMIT].rsplit(" ", 1)[0] + " …"
    if item.rest.strip(" .,:;)]—–-*•'\""):
        if plain._case(item.rest) != "U" or not head.isupper():
            return head
    parts = [head]
    j, blanks = item.line + 1, 0
    while j < min(stop, item.line + 9) and len(parts) < 4:
        s = " ".join(t.lines[j].split())
        if not s:
            blanks += 1
            if blanks > 2 or len(parts) > 1 and blanks > 1 and not s.isupper():
                break
            j += 1
            continue
        nxt = t.lines[j + 1].strip() if j + 1 < len(t.lines) else ""
        letters = [c for c in s if c.isalpha()]
        if not letters:
            break
        caps = sum(c.isupper() for c in letters) / len(letters) > 0.8 and len(s) <= 110 and len(letters) > 2
        alone = len(s) <= 70 and not nxt and letters[0].isupper() and not t.lines[j - 1].strip() and len(parts) == 1
        if not (caps or alone):
            break
        parts.append(s)
        blanks = 0
        j += 1
    return " / ".join(parts)[:TITLE_LIMIT * 2]


def _apparatus_heads(t: plain.Text, first: int, last: int, taken: set[int]) -> list[tuple[int, str]]:
    """Unnumbered front and back matter standing alone on its own line."""
    out: list[tuple[int, str]] = []
    seen: set[str] = set()
    total = t.words[-1] - t.words[t.start]
    for i in range(t.start, len(t.lines)):
        if first <= i <= last or i in taken:
            continue
        s = t.lines[i].strip()
        if not 5 <= len(s) <= 60 or not s[0].isupper():
            continue
        key = re.sub(r"[\W\d_]+", "", fold(s))
        kind = vocab.APPARATUS_WORDS.get(key)
        if not kind or kind in seen or re.search(r"\d", s):
            continue
        back = i > last
        if back != (kind in _BACK) and not (kind == "contents" and not back):
            continue
        if back and t.span(t.start, i) < 0.5 * total:
            continue
        if any(t.lines[j].strip() for j in (i - 1, i + 1) if 0 <= j < len(t.lines)):
            continue
        out.append((i, kind))
        seen.add(kind)
    return out


def slug(text: str) -> str:
    words = re.findall(r"[^\W\d_]{2,}", fold(text))
    return "-".join(words[:5]) or "heading"


def named_family(t: plain.Text, fams: list[plain.Family]) -> tuple[plain.Family | None, int]:
    """Headings named in the file's contents list that no numbered family holds."""
    found, listed, found_zones = contents.match(t.lines, t.start)
    t.zones.extend(found_zones)
    ends = sum(t.lines[line].rstrip().endswith((",", ":", ";")) for line, _ in found)
    if len({k for _, k in found}) < 0.75 * len(found) or ends > 0.4 * len(found):
        return None, listed
    if len(found) < CONTENTS_LEAST or len(found) < CONTENTS_SHARE * listed:
        return None, listed
    taken = sorted(i.line for f in fams for i in f.items)
    items = []
    for n, (line, _) in enumerate(found, 1):
        near = bisect_left(taken, line - 8)
        if near < len(taken) and taken[near] <= line + 3:
            continue
        printed = t.lines[line].strip()
        if printed[0] in "'\"‘“”*^°" or _PAGE_AT_END.search(printed) and not _YEAR_AT_END.search(printed):
            continue
        broken, _, _ = plain._flow(t, line, "")
        item = plain.Item(line, "heading", n, 1.0, 1.0, True, rest=t.lines[line])
        if not broken and not (plain._listed(t, item) and t.span(t.start, line) < 0.12 * t.words[-1]):
            items.append(item)
    if len(items) < CONTENTS_LEAST:
        return None, listed
    spans = sorted(t.span(x.line, y.line) for x, y in zip(items, items[1:]))
    stats = {"n": len(items), "runs": 1, "resets": 0, "missing": max(listed - len(found), 0), "quality": 1.0, "flow": 1.0,
             "clean": 1.0, "median_words": spans[len(spans) // 2], "cv": 0.0}
    if stats["median_words"] < 60:
        return None, listed
    return plain.Family("heading", "heading", items, [], stats), listed


def place(named: plain.Family, fams: list[plain.Family]) -> list[plain.Family]:
    """The named headings go above the families whose restarts they explain, and below the rest."""
    for k, f in enumerate(fams):
        inside = sum(i.line > named.items[0].line for i in f.items) / len(f.items)
        if plain._contains(named, f) >= 0.5 and inside >= 0.7:
            return fams[:k] + [named] + fams[k:]
    tops = fams[0].items if fams else []
    if tops and sum(i.line < tops[0].line or i.line > tops[-1].line for i in named.items) >= 0.7 * len(named.items):
        return [named] + fams
    return fams + [named]


def build_plain(raw: str, langs: list[str]) -> Outline:
    t = plain.prepare(raw, langs)
    fams = plain.families(t)
    keyed = [f for f in fams if f.kind not in plain.NUMBER_KINDS]
    if keyed:
        fams = [f for f in fams if f in keyed or steady(f)]
    named, listed = named_family(t, fams)
    if named:
        fams = plain.recount(place(named, fams))
    fams = keep_steady(t, fams)
    if not fams:
        return Outline("headings", "none", evidence={"words": t.words[-1] - t.words[t.start], "contents_entries": listed})
    order = {f.label: k for k, f in enumerate(fams)}
    level = {}
    depth = 0
    for k, f in enumerate(fams):
        if not (k and f.kind == fams[k - 1].kind):
            depth += 1
        level[f.label] = depth
    marks = []
    used: dict[int, int] = {}
    for f in fams:
        for it in f.items:
            if it.line in used:
                continue
            used[it.line] = 1
            marks.append((it.line, order[f.label], f, it))
    marks.sort(key=lambda m: (m[0], m[1]))
    first, last = marks[0][0], marks[-1][0]
    heads = _apparatus_heads(t, first, last, set(used))
    orphans = _orphans(fams)
    entries = [(ln, level[f.label], f, it) for ln, _, f, it in marks] + [(ln, 1, None, kind) for ln, kind in heads]
    entries.sort(key=lambda e: e[0])
    n_lines = len(t.lines)
    secs: list[Section] = []
    stack: list[tuple[int, str]] = []
    counts: dict[str, int] = {}
    for k, (ln, lv, f, it) in enumerate(entries):
        while f is not None and stack and (stack[-1][0] >= lv or ln in orphans):
            stack.pop()
        if f is None:
            label, title, app = it, " ".join(t.lines[ln].split()), True
        else:
            stop = entries[k + 1][0] if k + 1 < len(entries) else n_lines
            title = printed_title(t, it, stop)
            if f.kind == "heading":
                key = vocab.APPARATUS_WORDS.get(re.sub(r"[\W\d_]+", "", fold(title)))
                label, app = key or slug(title), bool(key)
            else:
                label, app = f"{LABEL.get(f.kind, f.label)}{it.value}", False
        above = [s[1] for s in stack] if f is not None else []
        ref = "/".join(above + [label])
        counts[ref] = counts.get(ref, 0) + 1
        own = label if counts[ref] == 1 else f"{label}~{counts[ref]}"
        full = "/".join(above + [own])
        if f is not None:
            stack.append((lv, own))
        end = n_lines
        for e in entries[k + 1:]:
            if e[1] <= lv or f is None or e[0] in orphans and e[2] is not None:
                end = e[0]
                break
        while end > ln + 1 and not t.lines[end - 1].strip():
            end -= 1
        secs.append(Section(full, lv, title, ln, end - 1, t.span(ln, end), app, text_hash(t.lines, ln, end - 1),
                            f is not None and it.weight < 0.5))
    grade, evidence = grade_plain(t, fams, secs, first)
    label_of = {f.label: LABEL.get(f.kind, f.label) for f in fams}
    gaps = [[label_of[f.label], a, b, ln + 1] for f in fams for ln, a, b in f.gaps]
    evidence["contents_lines"] = [[a + 1, b + 1] for a, b in sorted(set(t.zones))][:20]
    return Outline("headings", grade, secs, gaps, evidence)


def steady(f: plain.Family) -> bool:
    """A family whose sequence is whole enough to rest a citation on."""
    s = f.stats
    n = s["n"]
    miss = s["missing"] / (n + s["missing"])
    if f.kind == "heading":
        return n >= 5 and miss <= 0.25
    if s.get("paged", 0) >= 0.3:
        return False
    numeric = f.kind in plain.NUMBER_KINDS
    return (s["quality"] >= 0.7 and miss <= 0.1 and s["flow"] >= 0.95 and s["resets"] <= n / (12 if numeric else 5)
            and s["clean"] >= (0.5 if not s["missing"] else 0.7) and n >= (8 if numeric else 2 if f.kind in ("tome", "part", "book") else 3))


def keep_steady(t: plain.Text, fams: list[plain.Family]) -> list[plain.Family]:
    """Where whole sequences already divide the file, broken ones beside them are left out."""
    whole = [f for f in fams if steady(f)]
    count = sum(len(f.items) for f in whole)
    if count < 5 or len(whole) == len(fams):
        return fams
    first = min(f.items[0].line for f in whole)
    if t.span(first, len(t.lines)) < 0.6 * max(t.words[-1] - t.words[t.start], 1):
        return fams
    kept = [f for f in fams if f in whole or len(f.items) >= 0.5 * count]
    return plain.recount(kept) if len(kept) < len(fams) else fams


def _orphans(fams: list[plain.Family]) -> set[int]:
    """Lines where a numbering starts again though no division above it has opened: the
    division it belongs to was not found, so the last one found must not claim it."""
    out: set[int] = set()
    above: list[int] = []
    for f in fams:
        if above:
            for a, b in zip(f.items, f.items[1:]):
                if b.run != a.run and bisect_left(above, b.line + 1) == bisect_left(above, a.line + 1):
                    out.add(b.line)
        above = sorted(above + [i.line for i in f.items])
    return out


def grade_plain(t: plain.Text, fams, secs, first: int) -> tuple[str, dict]:
    body = max(t.words[-1] - t.words[t.start], 1)
    covered = sum(s.words for s in secs if s.level == min(x.level for x in secs) and not s.apparatus) / body
    families = {}
    good = True
    for f in fams:
        s = f.stats
        n = s["n"]
        ok = steady(f)
        good = good and ok
        families[f.label] = {"n": n, "missing": s["missing"], "resets": s["resets"], "quality": round(s["quality"], 2),
                             "clean": round(s["clean"], 2), "median_words": int(s["median_words"]), "ok": ok}
    n_all = sum(f.stats["n"] for f in fams)
    strong = good and covered >= 0.6 and n_all >= 5
    return ("strong" if strong else "partial"), {"words": body, "covered": round(covered, 3), "families": families}
