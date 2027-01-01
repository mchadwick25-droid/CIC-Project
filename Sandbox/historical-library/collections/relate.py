"""Joins the collections: one line for each link between a source, a person, a tradition, a brief, a picture, a recording and a film.

python collections/relate.py --collections FOLDER --catalogue FOLDER --inventory FOLDER --census census.json --finding FOLDER --finding-ids ids.json

Each link says how it is known: "recorded" was already written in the project's own files; "proposed" was matched by machine and waits for a person to agree.
"""
import argparse
import collections
import csv
import glob
import json
import re
import unicodedata
from pathlib import Path


def lines(path):
    return [json.loads(line) for line in open(path, encoding="utf-8")]


def plain(text):
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()
    return " ".join(re.findall(r"[a-z0-9]+", text))


ALONE = set("augustine jerome chrysostom luther calvin cyprian athanasius ambrose perpetua felicity wesley zwingli tertullian egeria macrina pachomius caedmon".split())


def names_of(row):
    found = {row.get("name"), row.get("short_name")} | {part for part in re.split(r" and | with ", row.get("name") or "")}
    full = plain(row.get("name"))
    for end in (" of hippo", " the great", " the younger", " of sinope"):
        full = full.removesuffix(end)
    return {plain(n) for n in found if n and (len(plain(n).split()) > 1 or plain(n) in ALONE or plain(n) == plain(row.get("name")))} | ({full} if len(full.split()) > 1 else set())


def main():
    ask = argparse.ArgumentParser()
    for name in ("collections", "catalogue", "inventory", "census", "finding", "finding-ids"):
        ask.add_argument("--" + name, required=True)
    args = ask.parse_args()
    place, catalogue = Path(args.collections), Path(args.catalogue)
    get = lambda name: lines(place / (name + ".jsonl"))
    tree, research, recordings, films, pictures = map(get, ("tree", "research", "recordings", "films", "pictures"))
    works, people = get("works"), get("people")
    entries, witnesses = lines(catalogue / "entries.jsonl"), lines(catalogue / "witnesses.jsonl")
    data = json.load(open(args.census))
    links, seen = [], set()

    def link(a, how, b, state, basis, **more):
        if a != b and (a, how, b) not in seen:
            seen.add((a, how, b))
            links.append({"from": a, "link": how, "to": b, "state": state, "basis": basis, **{k: v for k, v in more.items() if v}})

    on_tree, files = {row["id"][5:] for row in tree}, {row["file"]: row["id"] for row in entries}
    machine = json.loads((Path(__file__).parent / "subjects.json").read_text())
    for row in tree:
        for person in row.get("people", []):
            if person in on_tree:
                link("tree:" + person, "belongs to", row["id"], "recorded", "the tree's own data")
        for other in row.get("related") or []:
            if other in on_tree:
                link(row["id"], "related to", "tree:" + other, "recorded", "the tree's own data")
        for other in [row.get("told_within")] if isinstance(row.get("told_within"), str) else row.get("told_within") or []:
            if other in on_tree:
                link(row["id"], "told within", "tree:" + other, "recorded", "the tree's own data")
    for edge in data["edges"]:
        if edge["from"] in on_tree and edge["to"] in on_tree:
            link("tree:" + edge["from"], edge["type"], "tree:" + edge["to"], "recorded", "the tree's own data", confidence=edge.get("confidence"), checked=edge.get("verification_state"))
            for source in edge.get("sources") or []:
                name = str(source.get("file", "")).rsplit("/", 1)[-1]
                if name in files:
                    for end in ("from", "to"):
                        link("tree:" + edge[end], "has evidence in", "source:" + files[name], "recorded", "the tree's own data", lines=source.get("lines"))
    for group in ("movements", "stories"):
        for item in data[group]:
            for name in re.findall(r'cic/texts/([^"\s]+?\.(?:xml|txt|md|html?|json))', json.dumps(item)):
                if name in files:
                    link("tree:" + item["id"], "has evidence in", "source:" + files[name], "recorded", "the tree's own data")
    for row in research:
        folder = re.match(r"work/([^/]+)/", row["path"])
        for about in row.get("about", []):
            target = about if about.startswith(("film:", "world:")) else "tree:" + about
            link(row["id"], "is about", target, "proposed" if folder and folder[1] != about and folder[1] in machine else "recorded", "the folder it was filed in")
        for source in row.get("sources", []):
            link(row["id"], "draws on", "source:" + source, "recorded", "the file is named in the text")
    narratives = {(p.split(":", 1)[0], p.split(":", 1)[1]): r["id"] for r in research if r["kind"] == "narrative" for p in [r["branch"] + ":" + r["path"]] + r.get("copies", [])}
    for row in recordings:
        for about in row.get("about", []):
            link(row["id"], "is about", about if about.startswith("film:") else "tree:" + about, "recorded", "its file name")
        for spot in [row["branch"] + ":" + row["path"]] + row.get("copies", []):
            text = narratives.get((spot.split(":", 1)[0], row.get("narrative", "")))
            if text:
                link(row["id"], "speaks the text of", text, "recorded", "the recording's own record")
    for row in films:
        for about in row.get("about", []):
            link(row["id"], "is about", "tree:" + about, "recorded" if row["about_from"].startswith("the film") else "proposed", row["about_from"])
    for row in pictures:
        for use in row.get("used_in", []):
            link(row["id"], "is shown in", "film:" + use["film"], "recorded", "the film's own timeline", at=use.get("at"))
    for entry in csv.DictReader(open(Path(args.inventory) / "record_addresses.csv", encoding="utf-8")):
        if entry["address"] and entry["state"] == "addressed" and entry["world"] != "fix":
            link("finding:" + entry["record_id"], "quotes or cites", "passage:" + entry["address"], "recorded", "the record's own line numbers")
    for row in witnesses:
        link("witness:" + row["address"], "is a passage in", "source:" + row["book"], "recorded", "copied from the source and checked against it")

    persons = {name: row["id"] for row in tree if row["kind"] == "person" for name in names_of(row)}
    for row in people:
        for name in [row["name"]] + row["other_spellings"]:
            if plain(name) in persons:
                link(row["id"], "is the same person as", persons[plain(name)], "proposed", "the same name")
                break
    for work in works:
        for maker in work["by"]:
            link(maker, "wrote or issued", work["id"], "proposed", "identified from the title page")
        for file in work["files"]:
            link("source:" + file["id"], "is a copy of", work["id"], "proposed", "identified from the title page", form=file["form"])
        for file in work["also_inside"]:
            link("source:" + file, "contains", work["id"], "proposed", "identified from the contents")
    spotted = re.compile(r"(?<![a-z0-9])(" + "|".join(sorted(map(re.escape, persons), key=len, reverse=True)) + r")(?![a-z0-9])")
    for row in entries:
        for name in set(spotted.findall(plain(" ; ".join([row["title"], row["summary"]] + row["people"])))):
            link("source:" + row["id"], "names", persons[name], "proposed", "the name is in our description of it")
    for row in witnesses:
        for name in set(spotted.findall(plain(row["who"] + " ; " + row["headline"]))):
            link("witness:" + row["address"], "names", persons[name], "proposed", "the name is in our description of it")
    for row in pictures:
        for name in set(spotted.findall(plain(" ; ".join([row.get("caption", ""), row.get("note", "") or ""] + row.get("subjects", []))))):
            link(row["id"], "shows or names", persons[name], "proposed", "the name is in its caption or description")
    for row in research:
        if row["kind"] in ("narrative", "reference brief", "finding: figure", "event dossier", "tradition brief"):
            for name in set(spotted.findall(plain(row["title"]))):
                link(row["id"], "names", persons[name], "proposed", "the name is in its title")

    finding = {}
    for path in glob.glob(args.finding + "/*.json"):
        finding.update(json.load(open(path)))
    keys = json.load(open(getattr(args, "finding_ids")))
    kinds = {"w": "witness:", "t": "tree:", "s": "tree:"}
    rows = [{"about": kinds[keys[int(n)][0]] + keys[int(n)][2:], "themes": f["t"], "experience": f.get("x", ""), "question": f.get("q", ""), "compare": f.get("c", ""), "state": "proposed"} for n, f in sorted(finding.items(), key=lambda p: int(p[0]))]
    for name, out in (("relationships", links), ("discovery", rows)):
        with open(place / (name + ".jsonl"), "w", encoding="utf-8") as sheet:
            for row in out:
                sheet.write(json.dumps({k: v for k, v in row.items() if v not in ("", None, [])}, ensure_ascii=False) + "\n")
    count = collections.Counter((row["state"], row["link"]) for row in links)
    for (state, how), number in sorted(count.items()):
        print(number, state, how, sep=" | ")
    print(len(links), "links;", sum(r["state"] == "recorded" for r in links), "recorded;", len(rows), "finding entries")


if __name__ == "__main__":
    main()
