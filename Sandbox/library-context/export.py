"""One flat document per work and per passage, joined from what the repository already holds, for any search platform.

  python Sandbox/library-context/export.py <folder>      write works.jsonl, passages.jsonl, claims.jsonl and relations.jsonl
  python Sandbox/library-context/export.py --coverage    how many works carry each filterable value

Nothing is inferred. A value is given only where a structured field already holds it; otherwise it is null. A tradition's
years are the tradition's, never the work's, and are named so.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import identity
import manifest
import packs
import sheets

CENSUS = sheets.REPO / "cic-website" / "data" / "world-census.json"
LANGUAGE = re.compile(r"^Language:\s*(.+)$", re.M)
CODES = re.compile(r"-((?:[a-z]{3}-)*[a-z]{3})_")


def documents():
    census = json.loads(CENSUS.read_text(encoding="utf-8"))
    entries = {m["id"]: m for m in census["movements"]}
    rows = {(r["row_id"]): [] for rs in packs.map_rows().values() for r in rs}
    for rs in packs.map_rows().values():
        for r in rs:
            rows[r["row_id"]].append(r)
    states = json.loads(manifest.MANIFEST.read_text(encoding="utf-8"))["works"]
    ids = {w["record"]: (k, w["edition"]) for k, w in identity.load()["works"].items()}
    works, passages, claims = [], [], []
    for key, record in identity.held_records().items():
        own = [r for rid in record["row_ids"] for r in rows.get(rid, [])]
        wid, eid = ids.get(key, (None, None))
        header = "\n".join(sheets.lines_of(record["file"])[:20])
        written = LANGUAGE.search(header)
        dates = [r["date"] for r in own if (r.get("date") or {}).get("start") is not None]
        links = [{"tradition": r["entry"], "role": r["role"], "assignment": r["confidence"]} for r in own]
        held = [entries[x["tradition"]] for x in links if x["tradition"] in entries]
        base = {"work_id": wid, "edition_id": eid, "title": record["title"], "file": record["file"],
                "author_ids": sorted({r["author"] for r in own}), "traditions": links,
                "tradition_eras": sorted({m["era"] for m in held}),
                "tradition_regions": sorted({x for m in held for x in (m.get("regions") or [])}),
                "tradition_years": [{"tradition": m["id"], "start": m["start"], "end": m["end"]} for m in held],
                "work_years": [{k: d.get(k) for k in ("start", "end", "formation_confidence", "source")} for d in dates],
                "language_as_written": written.group(1).strip() if written else None,
                "language_codes": sorted({c for r in own for c in str(r.get("language") or "").split("-") if c}
                                         | {c for m in [CODES.search(record["file"])] if m for c in m.group(1).split("-")}),
                "review_state": states.get(key, {}).get("state")}
        works.append({**base, "in_brief": record["in_brief"], "gaps": [g["field"] for g in record["gaps"]]})
        for c in record["claims"]:
            claims.append({"claim_id": f"{wid}/{c['id']}", "work_id": wid, "field": c["field"], "basis": c["basis"],
                           "confidence": c["confidence"], "statement": c["statement"], "anchors": c["anchors"]})
        for p in record["passages"]:
            text = " ".join(re.sub(r"<[^>]*>", " ", x) for x in sheets.lines_of(record["file"])[p["lines"][0] - 1:p["lines"][1]])
            passages.append({"passage_id": f"{wid}/{p['id']}", **base, "ref": p.get("ref"), "lines": p["lines"],
                             "speaker": p["speaker"], "question_ids": p.get("questions", []), "generated_label": p["label"],
                             "generated_establishes": p["establishes"], "generated_limit": p["limit"],
                             "source_text": re.sub(r"\s+", " ", text).strip()})
    relations = [{k: v for k, v in e.items()} for e in census["edges"]]
    return works, passages, claims, relations


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", nargs="?", type=Path)
    parser.add_argument("--coverage", action="store_true")
    args = parser.parse_args(argv)
    sets = dict(zip(("works", "passages", "claims", "relations"), documents()))
    if args.coverage or not args.folder:
        works = sets["works"]
        for field in ("work_id", "author_ids", "traditions", "tradition_eras", "tradition_regions", "tradition_years",
                      "work_years", "language_as_written", "language_codes", "review_state"):
            print(f"{field}: {sum(bool(w[field]) for w in works)} of {len(works)}")
        print(f"passages with a question id: {sum(bool(p['question_ids']) for p in sets['passages'])} of {len(sets['passages'])}")
        print(f"claims: {len(sets['claims'])}; relations between traditions: {len(sets['relations'])}")
    if args.folder:
        args.folder.mkdir(parents=True, exist_ok=True)
        for name, items in sets.items():
            (args.folder / f"{name}.jsonl").write_text(
                "".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items), encoding="utf-8")
            print(name, len(items))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
