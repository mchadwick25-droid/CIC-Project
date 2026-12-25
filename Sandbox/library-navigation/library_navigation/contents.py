"""Headings a book's own table of contents names, found again in its body."""
from __future__ import annotations

import re
from bisect import bisect_left
from collections import defaultdict
from difflib import SequenceMatcher

from .numerals import fold

_ENTRY = re.compile(r"^(?P<title>.*?[^\W\d_]{3}.*?)(?:[\s.·•…,_*-]{2,}|\s)\W{0,2}(?P<page>\d{1,4})\W{0,3}$")
_LEAD = re.compile(r"^\W*(?:(?:chapter|chap|caput|cap|chapitre|kapitel|capitulo|capitolo|hoofdstuk|lecture|sermon|letter|book|part|no)\W+)?(?:[ivxlcdm]{1,8}|\d{1,3})[.)\]:—–-]+\s*", re.I)
WINDOW = 30
MIN_ENTRIES = 6
MIN_KEY = 7
SIMILAR = 0.86


def _key(s: str) -> str:
    return re.sub(r"[\W\d_]+", "", fold(s))


def zones(lines: list[str], start: int) -> list[tuple[int, int]]:
    """Stretches where lines keep ending in rising page numbers."""
    hits = []
    n = len(lines)
    limit = [(start, min(n, start + max(2500, n // 6))), (max(start, n - max(2500, n // 8)), n)]
    for a, b in limit:
        for i in range(a, b):
            s = lines[i].strip()
            if 6 <= len(s) <= 160:
                m = _ENTRY.match(s)
                if m:
                    hits.append((i, int(m.group("page"))))
    hits = sorted(set(hits))
    out = []
    cur: list[tuple[int, int]] = []

    def close():
        if len(cur) >= MIN_ENTRIES:
            pages = [p for _, p in cur]
            rising = sum(b >= a for a, b in zip(pages, pages[1:])) / (len(pages) - 1)
            if rising >= 0.7 and max(pages) - min(pages) >= 15:
                out.append((cur[0][0], cur[-1][0]))

    for h in hits:
        if cur and h[0] - cur[-1][0] > WINDOW:
            close()
            cur = []
        cur.append(h)
    close()
    return out


def entries(lines: list[str], zone: tuple[int, int]) -> list[tuple[str, str, int]]:
    """(key, key without its number, page) for each entry of a contents list."""
    out = []
    held: list[str] = []
    for i in range(max(zone[0] - 3, 0), zone[1] + 1):
        s = " ".join(lines[i].split())
        if not s:
            if len(held) > 2:
                held = []
            continue
        m = _ENTRY.match(s)
        if not m:
            held.append(s)
            held = held[-3:]
            continue
        title = m.group("title")
        for k in range(len(held) + 1):
            whole = " ".join(held[len(held) - k:] + [title])
            out.append((_key(_LEAD.sub("", whole)), k, int(m.group("page")), i))
        held = []
    return out


def _heading_lines(lines: list[str], start: int, skip: list[tuple[int, int]]) -> list[tuple[int, str, int]]:
    """(line, key, lines used) for each short stand-alone block of a page."""
    out = []
    n = len(lines)
    i = start
    while i < n:
        s = lines[i].strip()
        if not s or len(s) > 110 or s[0] in "[(*":
            i += 1
            continue
        before = i == 0 or not lines[i - 1].strip()
        caps = s.isupper()
        if not (before or caps) or any(a <= i <= b for a, b in skip):
            i += 1
            continue
        text = ""
        first = _LEAD.sub("", s)
        for j in range(i, min(i + 5, n)):
            t = lines[j].strip()
            if not t:
                break
            if len(t) > 110:
                break
            text += " " + (first if j == i else t)
            after = j + 1 >= n or not lines[j + 1].strip()
            if after or t.isupper():
                k = _key(text)
                if len(k) >= MIN_KEY:
                    out.append((i, k, j - i + 1))
        i += 1
    return out


def match(lines: list[str], start: int) -> tuple[list[tuple[int, str]], int, list[tuple[int, int]]]:
    """Body lines that carry a contents entry's title, in the order of the contents: (line, key), entry count, zones."""
    found = zones(lines, start)
    if not found:
        return [], 0, []
    best: tuple[list, int] = ([], 0)
    heads = None
    for zone in found:
        listed = entries(lines, zone)
        n_entries = sum(1 for e in listed if e[1] == 0)
        if n_entries < MIN_ENTRIES:
            continue
        if heads is None:
            heads = _heading_lines(lines, start, found)
            by_prefix = defaultdict(list)
            for h in heads:
                by_prefix[h[1][:3]].append(h)
                if len(h[1]) > 12:
                    by_prefix[h[1][3:6]].append(h)
        picks: dict[int, list] = {}
        for key, extra, page, src in listed:
            if len(key) < MIN_KEY:
                continue
            pool = {h[0]: h for h in by_prefix.get(key[:3], []) + by_prefix.get(key[3:6], [])}
            options = []
            for h in pool.values():
                a, b = key, h[1]
                if abs(len(a) - len(b)) > 0.25 * max(len(a), len(b)):
                    continue
                r = 1.0 if a == b else SequenceMatcher(None, a, b, autojunk=False).ratio()
                if r >= SIMILAR:
                    options.append((h[0], r))
            if options:
                old = picks.get(src)
                top = max(o[1] for o in options)
                if old is None or top > max(o[1] for o in old[0]):
                    picks[src] = (sorted(options), page, key)
        chain = _monotone([(o, p, k) for _, (o, p, k) in sorted(picks.items())])
        if len(chain) > len(best[0]):
            best = (chain, n_entries)
    return best[0], best[1], found


def _monotone(picks: list[tuple[list, int, str]]) -> list[tuple[int, str]]:
    """The longest choice of one line per entry whose lines rise with the entries; earliest lines win ties."""
    if not picks:
        return []
    tails: list[tuple[int, int, int]] = []
    ends: list[int] = []
    nodes: list[tuple[int, int, int]] = []
    for e, (options, _, _) in enumerate(picks):
        for line, _ in sorted(options, reverse=True):
            k = bisect_left(ends, line)
            prev = tails[k - 1][2] if k else -1
            nodes.append((line, e, prev))
            node = (line, e, len(nodes) - 1)
            if k == len(ends):
                ends.append(line)
                tails.append(node)
            else:
                ends[k] = line
                tails[k] = node
    out = []
    k = tails[-1][2]
    while k >= 0:
        line, e, prev = nodes[k]
        out.append((line, picks[e][2], picks[e][1]))
        k = prev
    out.reverse()
    return _in_step(out)


def _in_step(chain: list[tuple[int, str, int]]) -> list[tuple[int, str]]:
    """Drop a line whose distance from its neighbours does not fit the printed page numbers."""
    if len(chain) < 5:
        return [(a, b) for a, b, _ in chain]
    rates = sorted((b[0] - a[0]) / (b[2] - a[2]) for a, b in zip(chain, chain[1:]) if b[2] > a[2])
    if not rates:
        return []
    rate = rates[len(rates) // 2]
    offset = sorted(ln - rate * pg for ln, _, pg in chain)[len(chain) // 2]
    span = max(chain[-1][0] - chain[0][0], 1)
    slack = max(0.06 * span, 12 * rate)
    return [(ln, k) for ln, k, pg in chain if abs(ln - rate * pg - offset) <= slack]
