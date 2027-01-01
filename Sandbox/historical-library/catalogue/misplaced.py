"""Find entries written under the wrong number: their names fit another book of the same batch better than their own.

python catalogue/misplaced.py --home DIR     reads batch/, sheets/ and out/; writes misplaced.json
"""
import argparse
import json
import re
import unicodedata
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--home", type=Path, required=True)
a = ap.parse_args()


def words(text: str) -> set[str]:
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c)).lower()
    return {w for w in re.findall(r"\w{4,}", text)}


bad, seen = {}, 0
for b in sorted((a.home / "batch").glob("*.txt")):
    ids = [n for n in b.read_text().split() if (a.home / "out" / f"{n}.json").exists()]
    sheets = {n: words((a.home / "sheets" / f"{n}.txt").read_text()) for n in ids}
    for n in ids:
        try:
            e = json.loads((a.home / "out" / f"{n}.json").read_text())
        except ValueError:  # `catalogue.py collect` lists these
            continue
        seen += 1
        names = words(" ".join([e.get("title", ""), e.get("author", ""), e.get("editor", ""), *e.get("people", []), *e.get("places", []),
                                *(w.get("title", "") for w in e.get("works", []))]))
        common = set.intersection(*sheets.values()) if len(sheets) > 1 else set()
        names -= common
        if not names:
            continue
        fit = {m: len(names & s) / len(names) for m, s in sheets.items()}
        best = max(fit, key=fit.get)
        if (best != n and fit[best] > fit[n] + 0.15) or fit[n] < 0.2:
            bad[n] = {"title": e.get("title", ""), "own": round(fit[n], 2), "best": best, "best_fit": round(fit[best], 2)}
(a.home / "misplaced.json").write_text(json.dumps(bad, ensure_ascii=False, indent=1))
print(seen, "entries,", len(bad), "to look at")
for n, x in bad.items():
    print(n, x["own"], "->", x["best"], x["best_fit"], x["title"][:90])
