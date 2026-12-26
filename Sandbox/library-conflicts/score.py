"""Check every reported quotation against the held text, then compare the reports with the logged disputes.

python Sandbox/library-conflicts/score.py <sheets folder> <reports folder> [--list hits|extra|missed]

A report whose words are not at its line (within 12 lines) is thrown out before anything is counted.
"""
import argparse
import difflib
import json
import pathlib
import random
import re

import across


def bare(text):
    return re.sub(r"[\W_]+", "", across.fold(across.TAG.sub(" ", text)))


def quoted(entry):
    """True when the report's words stand at its line, allowing one letter in eight to differ."""
    path = across.TEXTS / pathlib.Path(str(entry.get("text"))).name
    if not path.is_file():
        return False
    first = int(entry["line"])
    held = bare("\n".join(t for _, t in across.lines(path.name, max(1, first - 12), first + 16)))
    parts = [bare(p) for p in re.split(r"\.\.\.|…|\[[^\]]*\]", entry["words"])]
    parts = [p for p in parts if len(p) >= 8]
    return bool(parts) and all(
        p in held or sum(b.size for b in difflib.SequenceMatcher(None, held, p, autojunk=False).get_matching_blocks()
                         if b.size > 3) >= len(p) * 0.875 for p in parts)


def load(sheets, reports):
    key = json.loads(sheets.with_name(sheets.name + "_key.json").read_text())
    for name in sorted(key):
        path = reports / f"{name}.json"
        if path.is_file():
            yield name, key[name], json.loads(path.read_text())


def item_text(sheets, name, item):
    text = (sheets / f"{name}.txt").read_text()
    head, _, rest = text.partition("[c1]")
    return head.strip() + "\n" + re.search(rf"^\[{item}\]\n.*?(?=^\[|\Z)", "[c1]" + rest, re.S | re.M).group(0)


def write_judging(sheets, reports, out):
    """Every report with a genuine quotation, shuffled and numbered, with nothing to show which were logged."""
    found = [(name, f) for name, _, report in load(sheets, reports) for f in report["found"] if quoted(f)]
    random.Random(20261226).shuffle(found)
    out.mkdir(parents=True, exist_ok=True)
    names = {}
    for n, (name, f) in enumerate(found, 1):
        names[f"J{n:03}"] = [name, f["item"], f["text"], f["line"]]
        (out / f"J{n:03}.txt").write_text(
            f"{item_text(sheets, name, f['item'])}\nTHE REPORT\n  point: {f['point']}\n  the item says: {f['ours']}\n"
            f"  the other text says: {f['theirs']}\n  at {f['text']} line {f['line']}: {f['words']}\n")
    out.with_name(out.name + "_names.json").write_text(json.dumps(names, indent=1))
    print(len(found), "reports to judge")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sheets", type=pathlib.Path)
    parser.add_argument("reports", type=pathlib.Path)
    parser.add_argument("--list", choices=("hits", "extra", "missed"))
    parser.add_argument("--judge", type=pathlib.Path, help="write the reports out for a blind judge")
    args = parser.parse_args()
    if args.judge:
        return write_judging(args.sheets, args.reports, args.judge)
    logged = {"serious": 0, "minor": 0}
    same = {"serious": 0, "minor": 0}
    records = items = extra = thrown = 0
    for name, key, report in load(args.sheets, args.reports):
        records += 1
        items += len(key["items"])
        good = [f for f in report["found"] if quoted(f)]
        thrown += len(report["found"]) - len(good)
        flagged = {f["item"] for f in good}
        for item, error in key["logged"].items():
            logged[error["severity"]] += 1
            same[error["severity"]] += item in flagged
            if args.list == ("hits" if item in flagged else "missed"):
                print(name, item, error["severity"], "| LOGGED:", error["what"][:300],
                      "| REPORTED:", [(f["ours"], f["theirs"], f["text"], f["line"]) for f in good if f["item"] == item])
        others = [f for f in good if f["item"] not in key["logged"]]
        extra += len({f["item"] for f in others})
        if args.list == "extra":
            for f in others:
                print(name, f["item"], f["sure"], "|", f["point"], "| OURS:", f["ours"], "| THEIRS:", f["theirs"],
                      "|", f["text"], f["line"], "|", f["words"][:160])
    print(f"{records} records, {items} items. Logged item reported: serious {same['serious']}/{logged['serious']}, "
          f"minor {same['minor']}/{logged['minor']}. Other items reported: {extra}. Thrown out, words not found: {thrown}")


if __name__ == "__main__":
    main()
