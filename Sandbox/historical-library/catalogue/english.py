"""Adds what is known of published English translations to the count of what can be read in English, and looks for open copies at the Internet Archive.

python catalogue/english.py --judged FOLDER --ids ids.json --collections FOLDER [--look]
"""
import argparse
import csv
import glob
import json
import re
import unicodedata
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SMALL = {"the", "and", "with", "from", "book", "history", "life", "letters", "works", "english", "translated", "saint", "holy"}


def words(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return [w for w in re.findall(r"[a-z]{4,}", text) if w not in SMALL]


def look(book):
    title, translator, year = (list(book) + ["", "", ""])[:3]
    name = words(translator.split(" and ")[0])[-1:]
    main = words(title)[:4]
    if not main:
        return []
    ask = " AND ".join(["title:(" + " AND ".join(main[:3]) + ")"] + ["(creator:%s OR title:%s OR description:%s)" % (n, n, n) for n in name] + ["mediatype:texts"])
    url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode([("q", ask), ("fl[]", "identifier"), ("fl[]", "title"), ("fl[]", "year"), ("fl[]", "language"), ("rows", 8), ("output", "json")])
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "library-catalogue/1.0"}), timeout=20) as reply:
                found = json.load(reply)["response"]["docs"]
            return [{"id": d["identifier"], "title": str(d.get("title"))[:140], "year": d.get("year")} for d in found
                    if str(d.get("language", "eng")).lower()[:3] in ("eng", "['e") and (not d.get("year") or int(str(d["year"])[:4]) < 1931 or not str(year)[:4].isdigit())][:3]
        except (OSError, ValueError, KeyError):
            continue
    return None


def main():
    ask = argparse.ArgumentParser()
    for name in ("judged", "ids", "collections"):
        ask.add_argument("--" + name, required=True)
    ask.add_argument("--look", action="store_true")
    args = ask.parse_args()
    place, ids, judged = Path(args.collections), json.load(open(args.ids)), {}
    for path in glob.glob(args.judged + "/*.json"):
        judged.update(json.load(open(path)))
    rows = list(csv.DictReader(open(place / "english.csv", encoding="utf-8")))
    known = {r["file"] for r in rows}
    groups = defaultdict(list)
    for r in rows:
        groups[r["work"]].append(r)
    inside = defaultdict(list)
    for line in open(place / "held_inside.jsonl", encoding="utf-8"):
        row = json.loads(line)
        if row["english"]:
            inside[row["file"]].append((set(words(row["author"])), set(words(row["work"]))))
    for r in rows:
        if r["state"] in ("in English", "English beside the original"):
            inside[r["file"]].append((set(words(r["author"])), set(words(r["title"]))))

    def shelved(author, item):
        names, found = set(words(author)), []
        for title in [o[0] for o in item["open"] if o]:
            wanted = set(words(title))
            for file, works in inside.items():
                if len(wanted) and any(names & a and len(wanted & w) >= min(2, len(w)) and w <= wanted | set(words(item.get("title", ""))) for a, w in works if w):
                    found.append(file)
        return sorted(set(found))

    wants = []
    for number, work in ids.items():
        item, mine = judged[number], groups[work]
        item["title"] = mine[0]["title"]
        sure = [f for f in item["here"] if f in known]
        here = sure or [f for f in shelved(mine[0]["author"], item) if f not in {r["file"] for r in mine}][:4]
        for r in mine:
            if here:
                r["state"], r["english_files"] = "English in another file here" if sure else "perhaps partly in English here", " ".join(here)
        if here:
            continue
        wants.append({"work": work, "title": mine[0]["title"], "author": mine[0]["author"], "written": mine[0]["written"], "language": mine[0]["language"], "words": sum(int(r["words"]) for r in mine),
                      "files": [r["file"] for r in mine], "form": mine[0]["form"], "published_english": item["english"], "open_translations": [{"title": o[0], "translator": o[1], "year": o[2]} for o in map(lambda o: (list(o) + ["", ""])[:3], item["open"])],
                      "translation_in_copyright": item["modern"], "value": item["value"], "why": item["why"], "sure": item["sure"], "translated_passages": sum(int(r["translated_passages"]) for r in mine),
                      "basis": "the model's own knowledge, not looked up"})
    if args.look:
        jobs = [o for w in wants for o in w["open_translations"]]
        with ThreadPoolExecutor(8) as pool:
            for o, found in zip(jobs, pool.map(lambda o: look((o["title"], o["translator"], o["year"])), jobs)):
                o["archive_org"] = found if found is not None else "no answer"
    with open(place / "english.csv", "w", newline="", encoding="utf-8") as out:
        table = csv.DictWriter(out, rows[0].keys())
        table.writeheader()
        table.writerows(rows)
    with open(place / "translation_wants.jsonl", "w", encoding="utf-8") as out:
        for w in sorted(wants, key=lambda w: (-w["value"], w["published_english"] != "none known", w["language"], w["title"])):
            out.write(json.dumps({k: v for k, v in w.items() if v not in ("", [])}, ensure_ascii=False) + "\n")
    print(len(wants), "works still without English here;", sum(bool(w["open_translations"]) for w in wants), "with an open translation named;",
          sum(any(isinstance(o.get("archive_org"), list) and o["archive_org"] for o in w["open_translations"]) for w in wants), "with a likely copy found")


if __name__ == "__main__":
    main()
