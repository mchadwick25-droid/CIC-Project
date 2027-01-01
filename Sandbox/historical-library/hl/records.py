"""The existing research records as one more route to the sources.

Reads records/ (never changes it) and finds which prototype passages each record cites,
by file and line range and by its verbatim quotation.
"""
import re
import sqlite3
from pathlib import Path

import yaml

from .store import ROOT, TEXTS

CITE = re.compile(r"cic/texts/([\w.\-]+\.(?:txt|xml))((?:,?\s*(?:and\s+)?(?:lines?|OCR lines?)?\s*\d[\d,]*\s*-\s*\d[\d,]*)*)")
RANGE = re.compile(r"(\d[\d,]*)\s*-\s*(\d[\d,]*)")
norm = lambda s: re.sub(r"[\W_]+", " ", s.lower()).strip()


def load(con: sqlite3.Connection) -> list[dict]:
    names = dict(con.execute("SELECT name,file_id FROM files"))
    starts, psg = {}, {}
    for name, fid in names.items():
        raw = (TEXTS / name).read_bytes().decode("utf-8", errors="replace")
        offs, at = [0], 0
        for line in raw.split("\n"):
            at += len(line) + 1
            offs.append(at)
        starts[name] = offs
        psg[name] = con.execute('SELECT pid,start,"end",text FROM passages WHERE file_id=? ORDER BY seq', (fid,)).fetchall()
    flat = {n: [(pid, norm(t)) for pid, _, _, t in rows] for n, rows in psg.items()}
    out = []
    for md in sorted((ROOT / "records").glob("*/*/*.md")):
        m = re.match(r"---\n(.*?)\n---", md.read_text(), re.S)
        if not m:
            continue
        try:
            r = yaml.load(m.group(1), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        except yaml.YAMLError:
            continue
        hits: list[int] = []
        named = set()
        for s in r.get("sources") or []:
            for name, tail in CITE.findall(" ".join(str(s.get("locus", "")).split())) if isinstance(s, dict) else []:
                if name not in names:
                    continue
                named.add(name)
                for a, b in RANGE.findall(tail):
                    a, b = int(a.replace(",", "")), int(b.replace(",", ""))
                    o = starts[name]
                    if 0 < a <= b < len(o) and b - a < 400:
                        lo, hi = o[a - 1], o[b]
                        hits += [pid for pid, x, y, _ in psg[name] if x < hi and y > lo]
        quote = norm(str(r.get("text", "")))
        if r.get("record_type") == "quote" and len(quote) > 30:
            key = " ".join(quote.split()[:10])
            hits += [pid for n in (named or names) for pid, t in flat[n] if key in t]
        if hits:
            rt = r.get("retrieval") or {}
            when = " ".join(map(str, rt.get("retrieve_when") or [])).replace("participant asks", "")
            means = (r.get("use_note") or {}).get("means", "") if isinstance(r.get("use_note"), dict) else ""
            out.append({"id": r.get("id"), "type": r.get("record_type"), "when": when,
                        "text": f"{when} {means} {str(r.get('text', ''))[:600]}", "pids": list(dict.fromkeys(hits))[:8]})
    return out
