"""Real questions asked of every file, with the passages prepared for a person to read and mark.

python evaluation/trial.py restate --home DIR               questions.json -> restate_in.json
python evaluation/trial.py search  --home DIR --db FULL.db  restated.json  -> in/<id>.txt for the reader
python evaluation/trial.py answers --home DIR --db FULL.db --inventory files.csv  out/<id>.json  -> answers.js, added to what is there

questions.json: [{"id", "question", "before"}]. A reader's reply:
{"verdict": "answered|partly|not answered", "say": "...", "keep": [{"n": 7, "who": "...", "why": "...", "english": "..."}]}
"""
import argparse
import csv
import json
import random
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hl.ingest import clean, parse  # noqa: E402
from hl.search import rrf  # noqa: E402
from hl.store import TEXTS, ref  # noqa: E402
from hl.whole import search  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["restate", "search", "answers"])
ap.add_argument("--home", type=Path, required=True)
ap.add_argument("--db", type=Path)
ap.add_argument("--inventory", type=Path)
ap.add_argument("--depth", type=int, default=25)
ap.add_argument("--most", type=int, default=6)
a = ap.parse_args()
for d in ("in", "out"):
    (a.home / d).mkdir(parents=True, exist_ok=True)
load = lambda name: json.loads((a.home / name).read_text())
save = lambda name, x: (a.home / name).write_text(json.dumps(x, ensure_ascii=False, indent=1))
qs = load("questions.json")


def passage(con, address: str, titles: dict[str, str]) -> dict:
    """The words at an address, the passages either side, and where the edition came from."""
    stem, span = address.rsplit(":", 1)
    start = int(span.split("-")[0])
    fid, name, fmt = con.execute("SELECT fid,name,format FROM files WHERE name IN (?,?)", (stem + ".txt", stem + ".xml")).fetchone()
    pid, path = con.execute("SELECT pid,path FROM passages WHERE fid=? AND start=?", (fid, start)).fetchone()
    raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
    near = {p: clean(raw[x:y], fmt != "plain") for p, x, y in
            con.execute('SELECT pid,start,"end" FROM passages WHERE fid=? AND pid BETWEEN ? AND ?', (fid, pid - 1, pid + 1))}
    meta = parse(TEXTS / name).meta
    return {"address": address, "title": titles.get(name) or stem.replace("_", ", ").replace("-", " ").capitalize(), "section": path, "text": near[pid], "before": near.get(pid - 1, "")[-700:],
            "after": near.get(pid + 1, "")[:700], "source": meta.get("source", ""), "rights": meta.get("rights", "")}


if a.cmd == "restate":
    save("restate_in.json", [{"id": q["id"], "earlier_turns": [q["before"]] if q.get("before") else [], "question": q["question"]} for q in qs])
elif a.cmd == "search":
    restated, found = load("restated.json"), {}
    for q in qs:
        i, lists, seen = restated[q["id"]], [], {}
        for t in [q["question"], i["standalone"], i["passage"], *i["phrasings"]]:
            hits = list(search(a.db, t, 40))
            seen.update({h["ref"]: h for h in hits})
            lists.append([h["ref"] for h in hits])
        shown = rrf(lists)[:a.depth]
        random.Random(q["id"]).shuffle(shown)
        found[q["id"]] = shown
        lines = [f"EARLIER: {q['before']}"] if q.get("before") else []
        lines += [f"QUESTION: {q['question']}", ""]
        for n, r in enumerate(shown, 1):
            lines += [f"[{n}] {seen[r]['title']} | {r.rsplit(':', 1)[0]} | {seen[r]['section'][-120:]}", seen[r]["text"][:1800], ""]
        (a.home / "in" / f"{q['id']}.txt").write_text("\n".join(lines))
    save("found.json", found)
else:
    found, con, out = load("found.json"), sqlite3.connect(a.db), {}
    titles = {Path(r["path"]).name: r["title"].split("; The ")[0] for r in csv.DictReader(a.inventory.open())}
    for q in qs:
        r = load(f"out/{q['id']}.json")
        keep = [{**passage(con, found[q["id"]][k["n"] - 1], titles), **{x: k.get(x, "") for x in ("who", "why", "english")}} for k in r["keep"][:a.most]]
        out[q["id"]] = {"verdict": r["verdict"], "say": r["say"], "passages": keep}
    f = a.home / "answers.js"
    old = json.loads(f.read_text()[len("window.TRIAL="):]) if f.exists() else {"answers": {}, "examples": []}
    old["answers"].update(out)
    have = {q["id"] for q in old["examples"]}
    old["examples"] += [q for q in qs if q.get("example") and q["id"] not in have]
    f.write_text("window.TRIAL=" + json.dumps(old, ensure_ascii=False))
print(a.cmd, len(qs))
