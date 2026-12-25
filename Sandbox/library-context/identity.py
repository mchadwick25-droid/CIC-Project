"""Permanent identities for editions, the works in them, and their passages.

An identity is minted once, says nothing about where a file sits, and is never changed or reused:

  ED-0001        one edition (one held text)
  LW-00001       one work as that edition gives it
  LW-00001/p3    one passage of that work

A fingerprint (sha256) says whether the content is the same. An identity says which thing it is. A corrected scan keeps
its identity and gets a new fingerprint; a renamed file keeps both.

  python Sandbox/library-context/identity.py mint                 give identities to new records and texts
  python Sandbox/library-context/identity.py moved <old> <new>    a text was renamed or relocated
  python Sandbox/library-context/identity.py check                every record has one identity, and every location resolves
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest
import sheets

REGISTER = manifest.HOME / "Identity.json"


def load() -> dict:
    if REGISTER.is_file():
        return json.loads(REGISTER.read_text(encoding="utf-8"))
    return {"editions": {}, "works": {}}


def save(register: dict) -> None:
    REGISTER.write_text(json.dumps(register, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def next_id(prefix: str, width: int, taken: dict) -> str:
    return f"{prefix}-{max((int(k.split('-')[1]) for k in taken), default=0) + 1:0{width}d}"


def mint(register: dict, records: dict[str, dict]) -> int:
    """`records` by record path (without suffix). Same content under a new name is the same edition."""
    editions, works = register["editions"], register["works"]
    by_file = {e["file"]: k for k, e in editions.items()}
    by_digest = {e["sha256"]: k for k, e in editions.items()}
    known = {w["record"] for w in works.values()}
    new = 0
    for key in sorted(records):
        name = records[key]["file"]
        if name not in by_file:
            found = manifest.digest(sheets.TEXTS / name)
            if found in by_digest and not (sheets.TEXTS / editions[by_digest[found]]["file"]).is_file():
                editions[by_digest[found]]["file"] = name
                by_file[name] = by_digest[found]
            else:
                eid = next_id("ED", 4, editions)
                editions[eid] = {"file": name, "sha256": found}
                by_file[name] = by_digest[found] = eid
        if key not in known:
            wid = next_id("LW", 5, works)
            works[wid] = {"edition": by_file[name], "title": records[key]["title"], "record": key,
                          "map_rows": records[key]["row_ids"]}
            new += 1
    return new


def mint_editions(register: dict, names: list[str]) -> int:
    """Every held text is an edition, whether or not a record describes it yet. Existing identities are untouched."""
    editions = register["editions"]
    held = {e["file"] for e in editions.values()}
    fresh = [n for n in sorted(names) if n not in held]
    at = max((int(k.split("-")[1]) for k in editions), default=0)
    for n, name in enumerate(fresh, at + 1):
        editions[f"ED-{n:04d}"] = {"file": name, "sha256": manifest.digest(sheets.TEXTS / name)}
    return len(fresh)


def moved(register: dict, old: str, new: str) -> str:
    for eid, edition in register["editions"].items():
        if edition["file"] == old:
            edition.setdefault("former_files", []).append(old)
            edition["file"] = new
            return eid
    raise KeyError(f"no edition is held as {old}")


def problems(register: dict, records: dict[str, dict]) -> list[str]:
    held = [w["record"] for w in register["works"].values()]
    out = [f"{key}: no identity" for key in records if key not in held]
    out += [f"{key}: two identities" for key in set(held) if held.count(key) > 1]
    out += [f"{wid}: record {w['record']} is missing" for wid, w in register["works"].items() if w["record"] not in records]
    out += [f"{eid}: {e['file']} is not held" for eid, e in register["editions"].items()
            if not (sheets.TEXTS / e["file"]).is_file()]
    return out


def held_records() -> dict[str, dict]:
    out = {}
    for path in sorted(sheets.RECORDS.rglob("*.json")):
        try:
            record = sheets.load(path)
            if not sheets.problems(record):
                out[str(path.relative_to(sheets.RECORDS).with_suffix(""))] = record
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Permanent identities for the Library's context records.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("mint")
    sub.add_parser("check")
    move = sub.add_parser("moved")
    move.add_argument("old")
    move.add_argument("new")
    args = parser.parse_args(argv)
    register = load()
    if args.command == "moved":
        print(moved(register, args.old, args.new))
        save(register)
        return 0
    records = held_records()
    if args.command == "mint":
        new = mint(register, records) + mint_editions(
            register, [p.name for p in sheets.TEXTS.iterdir() if p.suffix in (".txt", ".xml")])
        save(register)
        print(f"{new} new; {len(register['works'])} works in {len(register['editions'])} editions")
        return 0
    found = problems(register, records)
    print("\n".join(found) or "every record has one identity and every text is held")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
