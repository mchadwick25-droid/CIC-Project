"""Compare two ways of finding passages for a story, without the marker knowing which is which.

python -m evaluation.story_trial sheets --library DIR --questions FILE --handed DIR --logs DIR --to DIR
python -m evaluation.story_trial score --questions FILE --sheets DIR --marks DIR

`--handed` holds old-NAME.json and new-NAME.json, and `--logs` holds home-NAME/questions.jsonl from ask.py.
"""
import argparse
import json
import random
import re
import sqlite3
import sys
from pathlib import Path

WORTH = {"direct": 2, "useful": 1, "no": 0}


def letters(text):
    return re.sub(r"[\W_]+", "", text.lower())


def sheets(library, questions, handed, logs, out):
    sys.path.insert(0, str(library / "data"))
    import library as lib
    con, known = sqlite3.connect(f"file:{library / 'data/library.db'}?mode=ro", uri=True), lib.editions()
    files, cut = {r["file"]: k for k, r in known.items()}, {}

    def passages(name):
        if name not in cut:
            raw, row = lib.read(known[name]), known[name]
            cut[name] = [(f"{name}:{a}-{b}", lib.clean(raw[a:b], row["format"] != "plain")) for a, b in con.execute('SELECT start,"end" FROM passages WHERE edition=? ORDER BY start', (name,))]
        return cut[name]

    def place(file, quote):
        name = files.get(file.split("/")[-1]) or (file if file in known else None)
        want = letters(quote)
        if not name or len(want) < 30:
            return None
        every = passages(name)
        bare = [letters(t) for _, t in every]
        for i, t in enumerate(bare):
            if want in t or (i + 1 < len(bare) and want in t + bare[i + 1]):
                return every[i][0]

    draw, key, lost = random.Random(1793), {}, []
    out.mkdir(parents=True, exist_ok=True)
    for group in sorted({q["id"].split("-")[0] for q in questions}):
        first = {}
        for line in map(json.loads, (logs / f"home-{group}/questions.jsonl").open(encoding="utf-8")):
            if "ways" in line:
                first.setdefault(letters(line["ways"][0]), line["found"][:5])
        answers = {w: json.loads((handed / f"{w}-{group}.json").read_text()) for w in ("old", "new")}
        text = []
        for q in (q for q in questions if q["id"].startswith(group)):
            got = {"first": first.get(letters(q["question"]))}
            if got["first"] is None:
                lost.append(f"{q['id']}: the question was not asked as written")
                got["first"] = []
            for w in answers:
                got[w] = []
                for x in answers[w].get(q["id"], [])[:5]:
                    where = place(x["file"], x["quote"])
                    got[w].append(where)
                    if not where:
                        lost.append(f"{q['id']} {w} {x['file']}: {x['quote']}")
            pool = sorted({a for v in got.values() for a in v if a})
            draw.shuffle(pool)
            key[q["id"]] = {"passages": pool, **got}
            text.append(f"\n\n# {q['id']}  {q['question']}\n")
            for i, a in enumerate(pool, 1):
                name = a.rsplit(":", 1)[0]
                row, words = known[name], dict(passages(name))[a]
                text.append(f"\n[{q['id']}/{i}] {row['title'][:160]} | {row['author'] or 'author not named'} | written {row['written'] or 'not recorded'}\n{words[:1800]}\n")
        (out / f"sheet-{group}.txt").write_text("".join(text), encoding="utf-8")
    (out / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    print(sum(len(k["passages"]) for k in key.values()), "passages to mark;", len(lost), "not found in the original:")
    print("\n".join(lost))


def score(questions, place, marks):
    key = json.loads((place / "key.json").read_text())
    mark = {k: v for p in sorted(marks.glob("marks-*.json")) for k, v in json.loads(p.read_text()).items()}
    worth, rows = {}, []
    for q, k in key.items():
        for i, a in enumerate(k["passages"], 1):
            worth[q, a] = WORTH[mark[f"{q}/{i}"]]
        got = {w: sorted((worth.get((q, a), 0) for a in dict.fromkeys(k[w])), reverse=True) for w in ("old", "new", "first")}
        rank = {w: (max(g, default=0), g.count(2)) for w, g in got.items()}
        rows.append({"id": q, **{w: list(g) for w, g in got.items()}, "won": "new" if rank["new"] > rank["old"] else "old" if rank["old"] > rank["new"] else "tie"})
    for r in rows:
        print(r["id"], "old", r["old"], "new", r["new"], "first five", r["first"], r["won"])
    for group in [*sorted({r["id"].split("-")[0] for r in rows}), ""]:
        mine = [r for r in rows if r["id"].startswith(group)]
        print(f"\n{group or 'all'}: {len(mine)} questions; won by " + ", ".join(f"{w} {sum(r['won'] == w for r in mine)}" for w in ("new", "old", "tie")))
        for w in ("old", "new", "first"):
            print(f"  {w}: direct {sum(2 in r[w] for r in mine)}, useful or direct {sum(any(r[w]) for r in mine)}, passages {sum(len(r[w]) for r in mine)}, of them direct {sum(r[w].count(2) for r in mine)}, no use {sum(r[w].count(0) for r in mine)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ways = ap.add_subparsers(dest="way", required=True)
    s, c = ways.add_parser("sheets"), ways.add_parser("score")
    for n in ("library", "questions", "handed", "logs", "to"):
        s.add_argument("--" + n, type=Path, required=True)
    for n in ("questions", "sheets", "marks"):
        c.add_argument("--" + n, type=Path, required=True)
    a = ap.parse_args()
    asked = json.loads(a.questions.read_text())
    if a.way == "sheets":
        sheets(a.library, asked, a.handed, a.logs, a.to)
    else:
        score(asked, a.sheets, a.marks)
