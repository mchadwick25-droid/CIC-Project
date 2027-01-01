"""Joins the identified author and work of every file into one list of works, and counts what can be read in English.

python catalogue/works.py --found FOLDER --ids ids.json --entries entries.jsonl --witnesses witnesses.jsonl --out FOLDER
"""
import argparse
import collections
import csv
import glob
import json
import re
import unicodedata
from pathlib import Path

ARTICLES = {"the", "a", "an", "of", "on", "to", "and", "in", "st", "saint"}


def plain(text):
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()
    return " ".join(w for w in re.findall(r"[a-z0-9]+", text) if w not in ARTICLES)


def slug(text):
    return plain(text).replace(" ", "-")[:90]


def lines(path):
    return [json.loads(line) for line in open(path, encoding="utf-8")]


def write(path, rows):
    with open(path, "w", encoding="utf-8") as out:
        for row in rows:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    ask = argparse.ArgumentParser()
    for name in ("found", "ids", "entries", "witnesses", "out"):
        ask.add_argument("--" + name, required=True)
    args = ask.parse_args()
    ids, out = json.load(open(args.ids)), Path(args.out)
    found = {}
    for path in glob.glob(args.found + "/*.json"):
        found.update(json.load(open(path)))
    entries = {row["id"]: row for row in lines(args.entries)}
    seen = collections.Counter(row["address"].rsplit(":", 1)[0] for row in lines(args.witnesses))

    people, works, held = {}, {}, collections.defaultdict(list)

    def person(name, born="", died=""):
        key = slug(name)
        if not key:
            return ""
        row = people.setdefault(key, {"id": "person:" + key, "names": collections.Counter(), "years": collections.Counter(), "files": []})
        row["names"][name] += 1
        if born or died:
            row["years"][(born, died)] += 1
        return key

    files = []
    for number, file_id in (ids.items() if isinstance(ids, dict) else enumerate(ids)):
        item, entry = found[str(number)], entries[file_id]
        makers = [person(*(part + ["", "", ""])[:3]) for part in item["by"] if part and part[0]]
        for maker in makers:
            people[maker]["files"].append(file_id)
        key = ("+".join(sorted(makers)[:2]) or "unknown") + "/" + slug(item["work"])
        work = works.setdefault(key, {"id": "work:" + key, "title": item["work"], "original_title": "", "by": ["person:" + m for m in makers], "files": []})
        work["original_title"] = work["original_title"] or item.get("original", "")
        tongues = entry["languages"].split("+")
        english = "eng" in tongues
        row = {"id": file_id, "work": work["id"], "form": item["form"], "volume": item.get("volume", ""), "languages": tongues,
               "words": entry["words"], "english": english, "doubt": item.get("doubt", "")}
        work["files"].append(row)
        files.append(row)
        for author, title in [(h + ["", ""])[:2] for h in item.get("holds") or [] if h]:
            if title:
                held[(slug(author), slug(title))].append((file_id, english, author, title))

    by_title = collections.defaultdict(set)
    for key, work in works.items():
        makers, title = key.split("/", 1)
        for maker in makers.split("+"):
            by_title[(maker, title)].add(key)
    inside = collections.defaultdict(list)
    for pair, places in held.items():
        for key in by_title.get(pair, ()):
            inside[key] += places
    for key, work in works.items():
        own = {row["id"] for row in work["files"]}
        work["also_inside"] = sorted({place[0] for place in inside[key]} - own)
        work["english_files"] = sorted({row["id"] for row in work["files"] if row["english"]} | {p[0] for p in inside[key] if p[1]})
    write(out / "works.jsonl", sorted(works.values(), key=lambda row: row["id"]))
    write(out / "people.jsonl", [{"id": row["id"], "name": row["names"].most_common(1)[0][0], "other_spellings": [n for n, _ in row["names"].most_common()[1:]],
                                  "born": (row["years"].most_common(1) or [(("", ""), 0)])[0][0][0], "died": (row["years"].most_common(1) or [(("", ""), 0)])[0][0][1],
                                  "files": sorted(set(row["files"]))} for _, row in sorted(people.items())])
    write(out / "held_inside.jsonl", [{"author": author, "work": title, "file": file_id, "english": english} for places in held.values() for file_id, english, author, title in places])

    census = []
    for row in files:
        work, entry = works[row["work"][5:]], entries[row["id"]]
        others = [f for f in work["english_files"] if f != row["id"]]
        if row["languages"] == ["eng"]:
            state = "in English"
        elif row["english"]:
            state = "English beside the original"
        elif others:
            state = "English in another file here"
        else:
            state = "no English here"
        census.append({"file": row["id"], "state": state, "language": next((t for t in row["languages"] if t != "eng"), "eng"), "languages": entry["languages"],
                       "words": row["words"], "form": row["form"], "work": row["work"], "title": entry["title"], "author": entry["author"],
                       "english_files": " ".join(others), "translated_passages": seen[row["id"]], "scan": entry["scan"], "written": entry["written"],
                       "used_in_records": entry["used_in_records"] if isinstance(entry["used_in_records"], int) else len(entry["used_in_records"] or [])})
    with open(out / "english.csv", "w", newline="", encoding="utf-8") as sheet:
        table = csv.DictWriter(sheet, census[0].keys())
        table.writeheader()
        table.writerows(sorted(census, key=lambda r: (r["state"], r["language"], r["file"])))
    for state in sorted({r["state"] for r in census}):
        rows = [r for r in census if r["state"] == state]
        print(f"{state}: {len(rows)} files, {sum(r['words'] for r in rows):,} words")
    print(len(people), "people,", len(works), "works,", sum(len(w["files"]) > 1 for w in works.values()), "in more than one file")
    short = collections.Counter()
    for r in census:
        if r["state"] == "no English here":
            short[r["language"]] += r["words"]
    print(short.most_common(20))


if __name__ == "__main__":
    main()
