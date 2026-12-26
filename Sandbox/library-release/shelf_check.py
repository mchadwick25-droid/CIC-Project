"""List shelf rows that may give a tradition an outsider's work as its own. It reads the map and changes nothing.

  python Sandbox/library-release/shelf_check.py [--csv found.csv]

Three signs, each a reason to look and none a verdict:
  written against   the title is polemical and names the tradition it is shelved with as the tradition's own
  across a quarrel  the author's own shelf is elsewhere, and the family tree says those two argued with or broke from each other
  two roles         one shelf gives the same work by the same author two different roles
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import words
from build import CENSUS, MAP, alike, read_yaml, title_words

AGAINST = re.compile(r"\b(?:against|contra|adversus|aduersus|answer to|reply to|refut\w+|confut\w+|gegen|wider|contre|anti[- ]\w+|kata|errors? of)\b", re.I)
PLAIN = frozenset("christianity christian church churches tradition community communities movement early later latin greek roman orthodox catholic monasticism monastic "
                  "reform reformed under century centuries great east west eastern western world society house congregation congregations life".split())


def stems(text: str) -> set[str]:
    return {w[:6] for w in words.fold(text).split() if len(w) > 4 and w not in PLAIN}


def find(where: Path = MAP) -> tuple[list[dict], Counter]:
    tree = json.loads(CENSUS.read_text(encoding="utf-8"))
    census = {m["id"]: m for m in tree["movements"]}
    quarrel = {frozenset((e["from"], e["to"])) for e in tree["edges"] if e["type"] in ("argued against", "broke with")}
    shelves = {p.stem: read_yaml(p).get("works") or [] for p in sorted(where.glob("*.yaml")) if not p.name[0].isupper() and p.stem in census}
    homes = defaultdict(Counter)
    for shelf, rows in shelves.items():
        for r in rows:
            if r["role"] == "tradition":
                homes[r["author"]][shelf] += 1
    found, seen = [], Counter()
    for shelf, rows in shelves.items():
        m = census[shelf]
        names = stems(" ".join(str(m.get(k) or "") for k in ("name", "shortName", "informalName")) + " " +
                      " ".join(str(p.get("name") or p.get("person") or "").replace("-", " ") for p in m.get("people") or []))
        for r in rows:
            seen[r["role"]] += 1
            if r["role"] != "tradition":
                continue
            home, most = homes[r["author"]].most_common(1)[0]
            here = homes[r["author"]][shelf]
            signs = []
            if (cut := AGAINST.search(r["work"])) and names & (stems(r["work"][cut.start():]) - stems(r["author"].replace("-", " "))):
                signs.append("written against")
            if home != shelf and most > here and frozenset((home, shelf)) in quarrel:
                signs.append("across a quarrel")
            if signs:
                found.append({"shelf": shelf, "signs": "; ".join(signs), "author": r["author"], "author's main shelf": home, "work": r["work"],
                              "row": r["row_id"], "note": " ".join(str(r.get("note") or "").split())[:300]})
        by_author = defaultdict(list)
        for r in rows:
            by_author[r["author"]].append(r)
        for same in by_author.values():
            for r in same:
                other = next((o for o in same if o["role"] != r["role"] and o["row_id"] != r["row_id"]
                              and alike((r["source_file"], title_words(r["work"], r["author"])), (o["source_file"], title_words(o["work"], o["author"])))), None)
                if other and r["role"] == "tradition":
                    found.append({"shelf": shelf, "signs": f"two roles (also {other['role']})", "author": r["author"], "author's main shelf": homes[r["author"]].most_common(1)[0][0],
                                  "work": r["work"], "row": r["row_id"], "note": f"the other row: {other['row_id']}"})
    return found, seen


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--csv", type=Path)
    a = p.parse_args()
    found, seen = find()
    print(f"{sum(seen.values())} rows; {seen['tradition']} shelved as a tradition's own; {len({(f['shelf'], f['row']) for f in found})} rows show a sign")
    print(Counter(s.split(" (")[0] for f in found for s in f["signs"].split("; ")))
    if a.csv:
        with a.csv.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, list(found[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(found)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
