"""Write the W1d candidates as the smallest edits to the originals. Run from the repository root: python3 <this folder>/build.py"""
import pathlib
import re
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[5]
OUT = HERE / "candidates"
# Held back after review 4; see on-hold/README.md. They are written there, not to candidates/.
HOLD = {"hal.dw.sin-grace", "hal.source.jerome-ep48", "ijc.force.transmission-archival", "ijc.gravity.sacramental-institutional-tension", "ijc.term.martyrium", "pahc.demo.becoming-one-of-us"}


def place(rid):
    return (HERE / "on-hold" if rid in HOLD else OUT) / rid.split(".")[0] / f"{rid}.md"


def E(rid, edits, sources, guards):
    world = rid.split(".")[0]
    src = next((ROOT / "records" / world).glob(f"*/{rid}.md"))
    s = src.read_text(encoding="utf-8")
    for old, new in [("status: ready", "status: draft")] + edits:
        rx = re.compile(r"\s+".join(re.escape(w) for w in old.split()))
        n = len(rx.findall(s))
        if old == "status: ready":
            s = s.replace("\nstatus: ready\n", "\nstatus: draft\n", 1)
            continue
        if n != 1:
            sys.exit(f"{rid}: {n} matches for {old[:70]!r}")
        s = rx.sub(lambda m: new, s, count=1)
    s = s.replace("\n  status: reviewed\n", "\n  status: provisional\n", 1)
    if sources:
        block = "".join(f"- source_id: {i}\n  locus: '{l.replace(chr(39), chr(39) * 2)}'\n  license: public-domain\n" for i, l in sources)
        if "\nsources: []\n" in s:
            s = s.replace("\nsources: []\n", "\nsources:\n" + block, 1)
        else:
            m = re.search(r"\nsources:\n(( *)- (?:.*\n)(?:\2 +.*\n)*)+", s)
            ind = m.group(2)
            s = s[: m.end()] + "".join(ind + x + "\n" for x in block.rstrip("\n").split("\n")) + s[m.end():]
    if guards:
        if "\n  not_for:\n" in s:
            s = s.replace("\n  not_for:\n", "\n  not_for:\n" + "".join(f'    - "{g}"\n' for g in guards), 1)
        else:
            s = s.replace("\ncanon_question_id:", "\nclaim_guards:\n" + "".join(f"- {g}\n" for g in guards) + "canon_question_id:", 1)
    yaml.safe_load(s[4:].split("\n---", 1)[0])
    p = place(rid)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8")


def S(rid, world_id, author, work, edition, citation, volume, conf="Documented", note=None):
    rec = {"id": rid, "world_id": world_id, "record_type": "source", "schema_version": 2, "status": "draft", "register": "emic", "canon_cells": [],
           "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": conf, "divergence_note": note},
           "sources": [], "author": author, "work": work, "edition": edition, "citation": citation, "kind": "vendored", "rights_status": "public-domain",
           "attribution_status": "attributed", "discovery_channel": "overnight claim check, 2026-12-25", "external_ids": {"ccel_volume": volume}}
    p = place(rid)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("---\n" + yaml.safe_dump(rec, sort_keys=False, allow_unicode=True, width=110) + "---\nContents opened at the lines named above.\n", encoding="utf-8")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    import build  # noqa: F401
    for m in ("edits_hal", "edits_ijc", "edits_pahc", "edits_cores"):
        if (HERE / f"{m}.py").exists():
            __import__(m)
    print(sum(1 for _ in OUT.glob("*/*.md")), "candidates written")
