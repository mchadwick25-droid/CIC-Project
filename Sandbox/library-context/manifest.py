"""The manifest: which context records exist, how far each was checked, and whether its text has changed.

  python Sandbox/library-context/manifest.py collect <workflow journal> ...   add review results to the ledger
  python Sandbox/library-context/manifest.py build                            write Manifest.json
  python Sandbox/library-context/manifest.py stale                            records whose text changed since the build
  python Sandbox/library-context/manifest.py seat <record.json> ...           set anchors to the exact line of their words
  python Sandbox/library-context/manifest.py refind <record.json> [--write]   after a text changes, move anchors with it

A record's identity is its `work_key`; a passage's is `<work_key>#<passage id>`. Line numbers are locations, not
identities: the copied words find the place again when a text is updated.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheets

HOME = sheets.RECORDS.parent
LEDGER = HOME / "Audit" / "ledger.json"
MANIFEST = HOME / "Manifest.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ledger() -> dict:
    return json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.is_file() else {}


def collect(paths: list[Path]) -> dict:
    """Checker and auditor results by work. A result is told apart by its own fields, not by its label."""
    out = ledger()
    for path in paths:
        for line in path.read_text(encoding="utf-8").splitlines():
            entry = json.loads(line)
            result = entry.get("result")
            if entry.get("type") != "result" or not isinstance(result, dict):
                continue
            for work in result.get("works", []):
                if "items_opened" in work:
                    out.setdefault(work["key"], {})["check"] = {k: v for k, v in work.items() if k != "key"}
                elif "added_opened" in work:
                    out.setdefault(work["key"], {})["second_reading"] = {k: v for k, v in work.items() if k != "key"}
                elif "items_read" in work:
                    out.setdefault(work["key"], {})["audit"] = {k: v for k, v in work.items() if k != "key"}
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return out


def state(work: dict | None, valid: bool) -> str:
    if not valid:
        return "fails the automatic check"
    if work and work.get("check", {}).get("unusable"):
        return "marked unusable by the checker"
    if work and "audit" in work and "check" in work:
        return "checked and audited"
    return "checked" if work and "check" in work else "draft, automatic check only"


def build() -> dict:
    reviews, works, texts = ledger(), {}, {}
    for path in sorted(sheets.RECORDS.rglob("*.json")):
        key = str(path.relative_to(sheets.RECORDS).with_suffix(""))
        try:
            record = sheets.load(path)
            valid = not sheets.problems(record)
        except (ValueError, KeyError, TypeError, AttributeError):
            works[key] = {"state": "fails the automatic check"}
            continue
        name = record["file"]
        texts.setdefault(name, digest(sheets.TEXTS / name))
        works[key] = {"file": name, "record_sha256": digest(path), "claims": len(record["claims"]),
                      "passages": len(record["passages"]), "state": state(reviews.get(key), valid)}
    out = {"layer": "generated context (not source text, not translation)", "schema_version": sheets.SCHEMA_VERSION,
           "counts": dict(Counter(w["state"] for w in works.values())), "works": works, "text_sha256": texts}
    MANIFEST.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return out


def stale() -> list[str]:
    held = json.loads(MANIFEST.read_text(encoding="utf-8"))
    changed = {n for n, d in held["text_sha256"].items()
               if not (sheets.TEXTS / n).is_file() or digest(sheets.TEXTS / n) != d}
    return [k for k, w in held["works"].items() if w.get("file") in changed]


def spots(name: str, words: str, within: range | None = None) -> list[int]:
    """The lines where the words begin, in the whole text or in a stretch of it."""
    lines, wanted = sheets.lines_of(name), sheets.norm(words)
    near = [n for n in within or range(1, len(lines) + 1)
            if wanted[:12] in sheets.norm("\n".join(lines[n - 1:n + 1]))
            and wanted in sheets.norm("\n".join(lines[n - 1:n - 1 + sheets.ANCHOR_REACH]))]
    return [n for n in near if n + 1 not in near]


def seat(record: dict) -> dict:
    """Every anchor set to the exact line its words begin on, so that a later move can be measured."""
    for item in [a for c in record["claims"] for a in c["anchors"]] + [p["anchor"] for p in record["passages"]]:
        reach = range(item["line"], item["line"] + sheets.ANCHOR_REACH)
        found = spots(item.get("file", record["file"]), item["words"], reach)
        if found:
            item["line"] = found[0]
    return record


def refind(record: dict) -> tuple[dict, list[str]]:
    """Every seated anchor moved to the one place its words stand. Words found nowhere, or in several places, are
    reported and left alone."""
    lost: list[str] = []

    def move(label: str, anchor: dict) -> int:
        found = spots(anchor.get("file", record["file"]), anchor["words"])
        if len(found) != 1:
            lost.append(f"{label}: words found in {len(found)} places")
            return 0
        shift, anchor["line"] = found[0] - anchor["line"], found[0]
        return shift

    for claim in record["claims"]:
        for anchor in claim["anchors"]:
            move(claim["id"], anchor)
    for passage in record["passages"]:
        shift = move(passage["id"], passage["anchor"])
        passage["lines"] = [n + shift for n in passage["lines"]]
    return record, lost


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Track the Library's context records.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("collect").add_argument("journals", nargs="+", type=Path)
    sub.add_parser("build")
    sub.add_parser("stale")
    sub.add_parser("seat").add_argument("paths", nargs="+", type=Path)
    move = sub.add_parser("refind")
    move.add_argument("path", type=Path)
    move.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "collect":
        print(len(collect(args.journals)), "works in the ledger")
    elif args.command == "build":
        print(json.dumps(build()["counts"], indent=1))
    elif args.command == "stale":
        print("\n".join(stale()) or "no text has changed")
    elif args.command == "seat":
        for path in args.paths:
            path.write_text(json.dumps(seat(sheets.load(path)), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    else:
        record, lost = refind(sheets.load(args.path))
        print("\n".join(lost) or "every anchor found")
        if args.write and not lost:
            args.path.write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return 1 if lost else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
