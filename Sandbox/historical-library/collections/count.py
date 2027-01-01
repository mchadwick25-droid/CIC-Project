"""Counts the collections, straight from the lists. Every figure in the report comes from here.

python collections/count.py FOLDER [CATALOGUE_ENTRIES]
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

LICENCE = re.compile(r"public domain|cc0|cc by|cc-by|no known|open access|creative commons|published before|published 1[0-9]{3}", re.I)


def main():
    place = Path(sys.argv[1])
    get = lambda n: [json.loads(x) for x in open(place / (n + ".jsonl"), encoding="utf-8")]
    research, pictures, site, sound, films, tree = map(get, ("research", "pictures", "site_images", "recordings", "films", "tree"))
    links, works, people, wants, pairs, finding = map(get, ("relationships", "works", "people", "translation_wants", "picture_pairs", "discovery"))
    assets, english = (list(csv.DictReader(open(place / n, encoding="utf-8"))) for n in ("assets.csv", "english.csv"))

    def show(title, count):
        print("\n" + title + ": " + "; ".join(f"{k} {v:,}" for k, v in count))

    for name, rows in (("research", research), ("pictures", pictures), ("site images", site), ("recordings", sound)):
        copies = sum(len(r.get("copies", [])) for r in rows)
        print(f"{name}: {len(rows):,} different files; {copies:,} further copies of the same files")
    show("research status", Counter(r["status"] for r in research).most_common())
    show("research kind", Counter(re.sub(r"finding: .*", "finding", r["kind"]) for r in research).most_common())
    show("research nature", Counter(r["nature"] for r in research).most_common())
    print("research with a source in the Library", sum("sources" in r for r in research), "| sources so used", len({s for r in research for s in r.get("sources", [])}), "| with no subject link", sum("about" not in r for r in research), "| words", f"{sum(r['words'] for r in research):,}")
    show("tree", Counter(r["kind"] for r in tree).most_common())
    show("picture evidence", Counter(r.get("evidence", "not described") for r in pictures).most_common())
    show("picture kind", Counter(r.get("kind", "") for r in pictures).most_common())
    print("pictures without a credit", sum(not r.get("credit") for r in pictures), "| without a source", sum(not r.get("source") for r in pictures), "| credit names no licence", sum(not LICENCE.search(r.get("credit", "")) for r in pictures),
          "| no holder named", sum("holder" not in r for r in pictures), "| no date", sum("made" not in r for r in pictures), "| no place", sum("place" not in r for r in pictures), "| question about caption or crop", sum("query" in r for r in pictures),
          "| with share-alike", sum(bool(re.search(r"by-sa", r.get("credit", ""), re.I)) for r in pictures), "| non-commercial", sum(bool(re.search(r"by-nc|non-?commercial", r.get("credit", ""), re.I)) for r in pictures))
    show("credit with no licence named", Counter(r.get("credit", "") for r in pictures if not LICENCE.search(r.get("credit", ""))).most_common(40))
    show("picture pairs", Counter(r["state"] for r in pairs).most_common())
    print("used in more than one film", sum(len({u["film"] for u in r.get("used_in", [])}) > 1 for r in pictures))
    show("site images", Counter(r["kind"] for r in site).most_common())
    show("recordings", Counter(r["kind"] for r in sound).most_common())
    print("hours", round(sum(r["seconds"] for r in sound) / 3600, 1), "| with paragraph times", sum("paragraph_starts" in r for r in sound), "| no subject link", sum("about" not in r for r in sound), "| made with a synthetic voice, by their own record", sum("synthetic_voice" in r for r in sound))
    print("films", len(films), "| on YouTube", sum("youtube" in f for f in films), "| with chapters", sum(bool(f.get("chapters")) for f in films), "| with word times", sum(f.get("spoken_words", 0) > 0 for f in films), "| with picture times", sum(bool(f.get("timeline")) for f in films),
          "| picture showings", sum(len(f.get("timeline", [])) for f in films), "| timed words", sum(f.get("spoken_words", 0) for f in films))
    show("links", Counter(r["state"] for r in links).most_common())
    show("proposed links", Counter(r["link"] for r in links if r["state"] == "proposed").most_common())
    show("recorded links", Counter(r["link"] for r in links if r["state"] == "recorded").most_common())
    size = defaultdict(lambda: [0, 0])
    for row in assets:
        size[row["collection"]][0] += 1
        size[row["collection"]][1] += int(row["bytes"])
    show("assets, files and MB", [(k + f" ({v[0]:,} files) MB", round(v[1] / 1e6)) for k, v in sorted(size.items())])
    print("people", len(people), "| works", len(works), "| in more than one file", sum(len(w["files"]) > 1 for w in works), "| finding entries", len(finding))
    state = defaultdict(lambda: [0, 0])
    for row in english:
        state[row["state"]][0] += 1
        state[row["state"]][1] += int(row["words"])
    show("English", [(k + f" ({v[0]:,} files) words", v[1]) for k, v in sorted(state.items())])
    tongue = defaultdict(lambda: [0, 0])
    for row in english:
        if row["state"] == "no English here":
            tongue[row["language"]][0] += 1
            tongue[row["language"]][1] += int(row["words"])
    show("no English, by language", [(k + f" ({v[0]})", v[1]) for k, v in sorted(tongue.items(), key=lambda p: -p[1][1])[:25]])
    show("works without English here: published English", Counter(w["published_english"] for w in wants).most_common())
    print("works", len(wants), "| value 3", sum(w["value"] == 3 for w in wants), "| value 3, none known", sum(w["value"] == 3 and w["published_english"] == "none known" for w in wants), "| words in those", f"{sum(w['words'] for w in wants if w['value'] == 3 and w['published_english'] == 'none known'):,}",
          "| open translation named", sum("open_translations" in w for w in wants), "| likely copy found", sum(any(isinstance(o.get("archive_org"), list) and o["archive_org"] for o in w.get("open_translations", [])) for w in wants))
    poor = [r for r in english if r["scan"] in ("poor", "not readable")]
    show("poor scans", Counter(r["scan"] for r in poor).most_common())
    print("poor scans with no English here", sum(r["state"] == "no English here" for r in poor), "| words", f"{sum(int(r['words']) for r in poor):,}")
    show("themes", Counter(t for r in finding for t in r["themes"]).most_common())


if __name__ == "__main__":
    main()
