"""From a research record back to the words, the edition and where the edition came from.

python -m hl.trace all --db FULL.db --out record_addresses.csv     every record citation as an address in an unchanged file
python -m hl.trace one --db FULL.db RECORD_ID                      one record, followed all the way back
"""
import argparse
import csv
import re
import sqlite3
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from pathlib import Path

import yaml

from .ingest import clean, parse
from .records import norm
from .store import ROOT, TEXTS, ref

FILE = re.compile(r"cic/texts/([\w.\-]+\.(?:txt|xml))")
LINES = re.compile(r"\blines?\s+(?:approx\.?\s+)?(\d[\d,]*(?:\s*-\s*\d[\d,]*)?(?:(?:,|\s+and|,\s*and)\s+\d[\d,]*(?:\s*-\s*\d[\d,]*)?)*)")
SPAN = re.compile(r"(\d[\d,]*\d|\d)(?:\s*-\s*(\d[\d,]*\d|\d))?")


def records():
    for md in sorted((ROOT / "records").glob("*/*/*.md")):
        m = re.match(r"---\n(.*?)\n---", md.read_text(), re.S)
        try:
            r = yaml.load(m.group(1), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) if m else None
        except yaml.YAMLError:
            r = None
        if isinstance(r, dict) and r.get("id") and md.parts[-3] != "fix":
            yield md.parts[-3], r


@lru_cache(maxsize=8)
def text_of(name: str):
    raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
    return raw, [0, *(m.end() for m in re.finditer("\n", raw)), len(raw) + 1]


def pieces(con, name):
    row = con.execute("SELECT fid,format,sha256 FROM files WHERE name=?", (name,)).fetchone()
    return (row, con.execute('SELECT start,"end" FROM passages WHERE fid=? ORDER BY start', (row[0],)).fetchall()) if row else (None, [])


def quotes(r: dict) -> list[list[str]]:
    """The record's verbatim words, in the runs between ellipses."""
    if r.get("record_type") != "quote":
        return []
    runs = [norm(x).split() for x in re.split(r"\.\s?\.\s?\.|…|\[[^\]]*\]", str(r.get("text", "")))]
    return [x for x in runs if len(x) > 3]


def match(want: list[list[str]], body: str) -> str:
    """exact: every run stands there letter for letter. near: most four-word runs do. no: neither."""
    if not want:
        return ""
    if all(" ".join(q) in body for q in want):
        return "exact"
    have = body.split()
    grams = {tuple(have[i:i + 4]) for i in range(len(have))}
    mine = [tuple(q[i:i + 4]) for q in want for i in range(len(q) - 3)]
    return "near" if sum(g in grams for g in mine) > 0.6 * len(mine) else "no"


def addresses(con, r: dict, known: dict[str, dict]):
    want = quotes(r)
    for s in r.get("sources") or []:
        locus = " ".join(str(s.get("locus", "")).split()) if isinstance(s, dict) else ""
        names = list(FILE.finditer(locus))
        parts = [(m.group(1), locus[m.end():names[n + 1].start() if n + 1 < len(names) else None]) for n, m in enumerate(names)]
        if not parts and LINES.search(locus):
            home = set(FILE.findall(str(known.get(s.get("source_id"), ""))))
            parts = [(home.pop(), locus)] if len(home) == 1 else []
        for name, tail in parts:
            if not (TEXTS / name).exists():
                yield {"file": name, "state": "no such file"}
                continue
            spans = [(int(x.replace(",", "")), int((y or x).replace(",", ""))) for l in LINES.findall(tail) for x, y in SPAN.findall(l)]
            if not spans:
                yield {"file": name, "state": "file only"}
                continue
            (row, psgs), (raw, lines) = pieces(con, name), text_of(name)
            for a, b in spans:
                if not 0 < a <= b < len(lines):
                    yield {"file": name, "lines": f"{a}-{b}", "state": "lines outside the file"}
                    continue
                lo, hi = lines[a - 1], lines[b]
                first = max(0, bisect_right(psgs, (lo, 1 << 60)) - 1)
                hit = [p for p in psgs[first:first + 2000] if p[0] < hi and p[1] > lo]
                if not hit:
                    yield {"file": name, "lines": f"{a}-{b}", "state": "between passages"}
                    continue
                body = norm(" ".join(clean(raw[x:y], row[1] != "plain") for x, y in hit))
                yield {"file": name, "lines": f"{a}-{b}", "state": "addressed", "start": hit[0][0], "end": hit[-1][1],
                       "passages": len(hit), "sha256": row[2], "words": match(want, body)}


def through(r: dict, known: dict[str, dict]) -> list[str]:
    """Other records this one rests on."""
    return [s["source_id"] for s in r.get("sources") or [] if isinstance(s, dict) and s.get("source_id") in known and s["source_id"] != r["id"]]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["all", "one"])
    ap.add_argument("record", nargs="?")
    ap.add_argument("--db", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    con = sqlite3.connect(a.db)
    if a.cmd == "all":
        fields = ["record_id", "world", "type", "file", "lines", "state", "address", "passages", "words", "through", "sha256"]
        rows, every = [], list(records())
        known, direct = {r["id"]: r for _, r in every}, set()
        for world, r in every:
            got = list(addresses(con, r, known))
            if any(g["state"] == "addressed" for g in got):
                direct.add(r["id"])
            for g in got or [{"state": "no file cited"}]:
                if "start" in g:
                    g["address"] = ref(Path(g["file"]).stem, g.pop("start"), g.pop("end"))
                rows.append({"record_id": r["id"], "world": world, "type": r.get("record_type"), "through": " ".join(through(r, known)), **g})
        with a.out.open("w", newline="") as f:
            w = csv.DictWriter(f, fields, restval="")
            w.writeheader()
            w.writerows(rows)
        kinds = Counter()
        for _, r in every:
            kinds["an address of its own" if r["id"] in direct else "through a record that has one" if direct & set(through(r, known))
                  else "describes a source" if r.get("record_type") == "source" else "names no passage"] += 1
        best = {}
        for g in rows:
            if g.get("words"):
                best.setdefault(g["record_id"], set()).add(g["words"])
        print("records", len(every), dict(kinds))
        print("citations", Counter(g["state"] for g in rows))
        print("quotations", Counter("exact" if "exact" in x else "near" if "near" in x else "no" for x in best.values()))
    else:
        every = {r["id"]: (world, r) for world, r in records()}
        world, r = every[a.record]
        print(f"RECORD   {r['id']} ({world}, {r.get('record_type')}), confidence: {(r.get('confidence') or {}).get('formation_confidence', 'not stated')}")
        print("SAYS    ", " ".join(str(r.get("text", "")).split())[:600])
        for g in addresses(con, r, {k: v[1] for k, v in every.items()}):
            print(f"\nCITES    {g['file']} lines {g.get('lines', '-')}: {g['state']}; quoted words there: {g.get('words') or 'not a quotation'}")
            if "start" not in g:
                continue
            p = parse(TEXTS / g["file"])
            here = next(x for x in p.passages if x.start == g["start"])
            print("ADDRESS ", ref(p.file_id, g["start"], g["end"]))
            print("PLACE   ", p.sections[here.section].path)
            print("READS   ", clean(text_of(g["file"])[0][g["start"]:g["end"]], p.fmt != "plain")[:700])
            m = p.meta
            print("EDITION ", m.get("title", ""), "|", m.get("publication date") or m.get("date", ""))
            print("CAME FROM", m.get("source", "not stated"), "| rights:", m.get("rights", "not stated"))
            print("FILE     sha256", p.sha256)
