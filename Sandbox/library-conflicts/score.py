"""Check every reported quotation against the held text, then compare the reports with the logged disputes.

python Sandbox/library-conflicts/score.py <sheets folder> <reports folder> [--list hits|extra|missed]

A report whose words are not at its line (within 12 lines) is thrown out before anything is counted.
"""
import argparse
import difflib
import json
import pathlib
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


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sheets", type=pathlib.Path)
    parser.add_argument("reports", type=pathlib.Path)
    parser.add_argument("--list", choices=("hits", "extra", "missed"))
    args = parser.parse_args()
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
