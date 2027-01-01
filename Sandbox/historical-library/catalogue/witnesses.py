"""Full translations of the passages most worth reading, each with its setting and a check against the original.

python catalogue/witnesses.py lists   --entries entries.jsonl --home DIR          lists/<n>.txt for choosing
python catalogue/witnesses.py sheets  --entries entries.jsonl --home DIR --db DB  chosen/<n>.json -> sheets/<k>.txt
python catalogue/witnesses.py collect --entries entries.jsonl --home DIR --db DB --out witnesses.jsonl
                                                                                  out/<k>.json and checked/<k>.json -> witnesses.jsonl
A chooser follows choose.md, a translator witness.md, and a checker check.md.
"""
import argparse
import json
import random
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hl.ingest import clean  # noqa: E402
from hl.store import TEXTS  # noqa: E402


def plain(x):
    """A reader sees the book, not the working sheet it was read from."""
    if not isinstance(x, str):
        return x
    x = re.sub(r"\b([Oo])n the sheet\b", lambda m: ("I" if m[1] == "O" else "i") + "n this book", x)
    x = re.sub(r" \(passages? [^)]*\)", "", x)
    return re.sub(r"\b([Tt])(?:he|his) sheet\b", lambda m: m[1] + "his book", x)


ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["lists", "sheets", "collect"])
ap.add_argument("--entries", type=Path, required=True)
ap.add_argument("--home", type=Path, required=True)
ap.add_argument("--db", type=Path)
ap.add_argument("--out", type=Path)
ap.add_argument("--per-list", type=int, default=220)
ap.add_argument("--around", type=int, default=3, help="passages shown on each side")
a = ap.parse_args()
for d in ("lists", "chosen", "sheets", "out", "checked"):
    (a.home / d).mkdir(parents=True, exist_ok=True)
entries = {e["id"]: e for e in map(json.loads, a.entries.open())}
finds = {f["address"]: (e, f) for e in entries.values() for f in e.get("finds", [])}

if a.cmd == "lists":
    keys = sorted(finds)
    random.Random(1).shuffle(keys)
    (a.home / "keys.json").write_text(json.dumps(keys))
    for n in range(0, len(keys), a.per_list):
        rows = []
        for i, k in enumerate(keys[n:n + a.per_list], n):
            e, f = finds[k]
            rows.append(f"{i} | {e['title'][:90]} | {e.get('written') or ', '.join(e['era'])} | {e['languages'].split('+')[0]} | scan {e['scan']} | "
                        f"{'in our records' if e['used_in_records'] else 'not in our records'} | {f['what']} {f['why']}")
        (a.home / "lists" / f"{n // a.per_list}.txt").write_text("\n".join(rows))
    print(len(keys), "passages,", -(-len(keys) // a.per_list), "lists")
elif a.cmd == "sheets":
    con, keys = sqlite3.connect(a.db), json.loads((a.home / "keys.json").read_text())
    picked = sorted({int(x) for f in (a.home / "chosen").glob("*.json") for x in json.loads(f.read_text())})
    for k in picked:
        e, f = finds[keys[k]]
        start = int(f["address"].rsplit(":", 1)[1].split("-")[0])
        fid, fmt = con.execute("SELECT fid,format FROM files WHERE name=?", (e["file"],)).fetchone()
        pid = con.execute("SELECT pid FROM passages WHERE fid=? AND start=?", (fid, start)).fetchone()[0]
        raw = (TEXTS / e["file"]).read_text(encoding="utf-8", errors="replace", newline="")
        lines = [f"BOOK {json.dumps({x: e.get(x) for x in ('title', 'author', 'editor', 'written', 'printed', 'voice', 'languages', 'summary', 'caution')}, ensure_ascii=False)}",
                 f"CHOSEN BECAUSE {f['what']} {f['why']}", ""]
        spans = {}
        for p, s, t, path in con.execute('SELECT pid,start,"end",path FROM passages WHERE fid=? AND pid BETWEEN ? AND ? ORDER BY pid',
                                         (fid, pid - a.around, pid + a.around)):
            spans[p - pid] = [s, t]
            lines.append(f"[{p - pid:+d}]{' THE CHOSEN PASSAGE' if p == pid else ''} ({path[-90:]}) {clean(raw[s:t], fmt != 'plain')}\n")
        (a.home / "sheets" / f"{k}.txt").write_text("\n".join(lines))
        (a.home / "sheets" / f"{k}.json").write_text(json.dumps(spans))
    print(len(picked), "sheets")
else:
    formats = dict(sqlite3.connect(a.db).execute("SELECT name,format FROM files"))
    keys, rows, dropped = json.loads((a.home / "keys.json").read_text()), [], []
    for f in sorted((a.home / "out").glob("*.json"), key=lambda p: int(p.stem)):
        d = json.loads(f.read_text())
        c = a.home / "checked" / f.name
        check = json.loads(c.read_text()) if c.exists() else None
        fixed = (check or {}).get("corrected") or {}
        if not check or check["verdict"] == "drop" or (d.get("drop") and not {"from", "to", "english"} <= fixed.keys()):
            dropped.append(f.stem)
            continue
        e, _ = finds[keys[int(f.stem)]]
        spans = json.loads((a.home / "sheets" / f"{f.stem}.json").read_text())
        d |= fixed
        first, last = spans[str(d["from"])], spans[str(d["to"])]
        raw = (TEXTS / e["file"]).read_text(encoding="utf-8", errors="replace", newline="")
        rows.append({"book": e["id"], "address": f"{e['id']}:{first[0]}-{last[1]}", "original": clean(raw[first[0]:last[1]], formats[e["file"]] != "plain"),
                     "check": check["verdict"], "english": d["english"], "themes": d["themes"],
                     **{x: plain(d[x]) for x in ("headline", "who", "when", "where", "setting", "limits")}})
    a.out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(len(rows), "kept,", len(dropped), "dropped", dropped[:20])
