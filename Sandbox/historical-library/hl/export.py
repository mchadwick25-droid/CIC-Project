"""Write part of the Library as a plain-file package that needs none of our software.

python -m hl.export --db LIB.db --out DIR [--annotations FILE.json] file_id ...
Layout follows BagIt (RFC 8493): data/ holds everything, manifest-sha256.txt checks it.
"""
import argparse
import csv
import hashlib
import json
import shutil
import sqlite3
from pathlib import Path

from .records import load as load_records
from .store import TEXTS, ref

RELATED = {  # edition -> (relation, edition). Same work in another language or translation.
    "cyprian_epistulae-lat_hartel1871-csel3-tei": ("original-text-of", "anf05_hippolytus-cyprian-caius-novatian"),
    "cyprian_de-opere-et-eleemosynis-lat_hartel1868-csel3-tei": ("original-text-of", "anf05_hippolytus-cyprian-caius-novatian"),
    "egeria_pilgrimage-of-etheria_mcclure-feltoe1919": ("same-work-as", "egeria_pilgrimage-of-silvia_bernard1896"),
    "teresa-of-avila_libro-de-la-vida-spa_silverio1915": ("original-text-of", "teresa-of-avila_life_lewis1904"),
}
sha = lambda b: hashlib.sha256(b).hexdigest()


def jsonl(path: Path, rows) -> int:
    n = 0
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            n += 1
    return n


def export(db: Path, out: Path, ids: list[str], annotations: dict[str, dict]) -> dict:
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    shutil.rmtree(out, ignore_errors=True)
    data = out / "data"
    (data / "originals").mkdir(parents=True)
    q = f"({','.join('?' * len(ids))})"
    files = con.execute(f"SELECT * FROM files WHERE file_id IN {q} ORDER BY file_id", ids).fetchall()
    assert len(files) == len(ids), set(ids) - {f["file_id"] for f in files}
    for f in files:
        shutil.copyfile(TEXTS / f["name"], data / "originals" / f["name"])
    with (data / "editions.csv").open("w", newline="", encoding="utf-8") as h:
        w = csv.writer(h)
        w.writerow("edition_id file sha256 format language title creator published rights source".split())
        w.writerows([f["file_id"], f["name"], f["sha256"], f["format"], f["lang"], f["title"], f["creator"],
                     f["published"], f["rights"], f["source"]] for f in files)
    n = {"editions": len(files)}
    n["sections"] = jsonl(data / "sections.jsonl", ({"edition_id": r["file_id"], "n": r["n"], "label": r["label"],
        "path": r["path"], "start": r["start"]} for r in con.execute(f"SELECT * FROM sections WHERE file_id IN {q} ORDER BY file_id,n", ids)))
    P = con.execute(f"SELECT * FROM passages WHERE file_id IN {q} ORDER BY file_id,seq", ids).fetchall()
    rid = {r["pid"]: ref(r["file_id"], r["start"], r["end"]) for r in P}
    n["passages"] = jsonl(data / "passages.jsonl", ({"id": rid[r["pid"]], "edition_id": r["file_id"], "start": r["start"],
        "end": r["end"], "section": r["section"], "sequence": r["seq"], "text_sha256": sha(r["text"].encode()),
        "attribution": {"author": r["author"], "composed": [r["year_from"], r["year_to"]], "place": r["place"],
                        "stance": r["stance"], "basis": "assigned-for-experiment-unchecked"}} for r in P))
    with (data / "shelves.csv").open("w", newline="", encoding="utf-8") as h:
        w = csv.writer(h)
        w.writerow(["edition_id", "shelf", "role"])
        rows = con.execute(f"SELECT file_id,shelf,role FROM shelves WHERE file_id IN {q} ORDER BY 1,2", ids).fetchall()
        w.writerows(map(tuple, rows))
        n["shelf_links"] = len(rows)
    with (data / "relations.csv").open("w", newline="", encoding="utf-8") as h:
        w = csv.writer(h)
        w.writerow(["edition_id", "relation", "other_edition_id"])
        rel = [(a, r, b) for a, (r, b) in RELATED.items() if a in ids]
        w.writerows(rel)
        n["relations"] = len(rel)
    n["evidence_links"] = jsonl(data / "evidence.jsonl", ({"record_id": r["id"], "record_type": r["type"], "useful_when": r["when"],
        "passages": [rid[p] for p in r["pids"] if p in rid]} for r in load_records(con2(db)) if any(p in rid for p in r["pids"])))
    n["annotations"] = jsonl(data / "annotations.jsonl", ({"@context": "http://www.w3.org/ns/anno.jsonld", "type": "Annotation",
        "motivation": "describing", "generator": "machine-generated search aid; never evidence", "body": annotations[str(pid)],
        "target": rid[pid]} for pid in rid if str(pid) in annotations))
    for f in ("FORMAT.md", "rebuild.py"):
        shutil.copyfile(Path(__file__).resolve().parents[1] / "portable" / f, data / f)
    (out / "bagit.txt").write_text("BagIt-Version: 1.0\nTag-File-Character-Encoding: UTF-8\n")
    lines = [f"{sha(p.read_bytes())}  {p.relative_to(out).as_posix()}" for p in sorted(data.rglob("*")) if p.is_file()]
    (out / "manifest-sha256.txt").write_text("\n".join(lines) + "\n")
    return n


def con2(db: Path):
    return sqlite3.connect(db)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--annotations", type=Path)
    ap.add_argument("ids", nargs="+")
    a = ap.parse_args()
    ann = json.loads(a.annotations.read_text()) if a.annotations else {}
    print(json.dumps(export(a.db, a.out, a.ids, ann)))
