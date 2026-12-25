"""Evidence packs: what the repository already holds about each work, gathered so nobody researches it twice.

  python Sandbox/library-context/packs.py <output folder> [--entries id,id,...]

Writes one text pack per work and `jobs.json`, ordered by how many world records name the text. Without
--entries it covers every text that a world's records name; with it, the own-voice works of those Atlas entries.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
TEXTS = REPO / "cic" / "texts"
MAP = REPO / "cic" / "corpus-map"
RECORDS = REPO / "records"
NAME = re.compile(r"[A-Za-z0-9][\w\-.]*\.(?:txt|xml)")
HELD = ("author", "work", "edition", "citation", "rights_status", "attribution_status", "passages_licensed", "date")


def slug(text: str, size: int = 60) -> str:
    plain = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:size].strip("-")
    return plain or f"work-{hashlib.sha256(text.encode()).hexdigest()[:8]}"


def map_rows() -> dict[str, list[dict]]:
    rows: dict[str, list[dict]] = defaultdict(list)
    for path in sorted(MAP.glob("*.yaml")):
        if path.name[0].isupper():
            continue
        for row in yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader).get("works") or []:
            rows[row["source_file"]].append({"entry": path.stem, **row})
    return rows


def record_use() -> tuple[dict[str, Counter], dict[str, list[dict]]]:
    use: dict[str, Counter] = defaultdict(Counter)
    held: dict[str, list[dict]] = defaultdict(list)
    for path in sorted(RECORDS.rglob("*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        names = {n for n in NAME.findall(text) if (TEXTS / n).is_file()}
        world = path.relative_to(RECORDS).parts[0]
        if world == "fix":
            continue
        for name in names:
            use[name][world] += 1
        if names and "\nrecord_type: source" in text:
            front = yaml.load(text.split("\n---", 1)[0].lstrip("-\n"), Loader=yaml.CSafeLoader)
            for name in names:
                held[name].append(front)
    return use, held


def header(name: str) -> str:
    with (TEXTS / name).open(encoding="utf-8", errors="replace") as handle:
        first = [line.strip() for _, line in zip(range(60), handle)]
    return "\n".join(f"{n}: {line[:1200]}" for n, line in enumerate(first, 1) if line and not line.startswith(("<!", "<?")))[:7000]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--entries", default="")
    args = parser.parse_args(argv)
    entries = set(filter(None, args.entries.split(",")))
    args.out.mkdir(parents=True, exist_ok=True)
    rows, (use, held) = map_rows(), record_use()
    registry = {e["filename"]: e.get("notes", "") for e in
                yaml.load((TEXTS / "REGISTRY.yaml").read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)}
    jobs, taken = [], set()
    for name in sorted(rows if entries else use):
        works: dict[str, list[dict]] = defaultdict(list)
        for row in rows[name]:
            works[row["work"]].append(row)
        for work, own in works.items():
            if entries and not any(r["entry"] in entries and r["role"] == "tradition" for r in own):
                continue
            stem = name.rsplit(".", 1)[0]
            key = f"{slug(stem, 50)}/{slug(work)}"
            base, n = key, 2
            while key in taken:
                key, n = f"{base}-{n}", n + 1
            taken.add(key)
            author = own[0]["author"]
            words = {w for w in re.split(r"[^a-z]+", f"{work} {author}".lower()) if len(w) > 4}
            near = sorted(held[name], key=lambda f: -sum(w in str(f.get("work", "")).lower() for w in words))[:4]
            parts = [f"WORK KEY: {key}", f"TEXT: cic/texts/{name}", f"WORK: {work}", "", "== CORPUS MAP ROWS =="]
            parts += [f"- {r['row_id']} | entry {r['entry']} | {r['role']} | {r['confidence']} | author {r['author']}\n"
                      f"  locus: {str(r.get('locus')).strip()[:700]}\n  note: {str(r.get('note')).strip()[:900]}" for r in own]
            parts += ["", "== REGISTRY NOTE ==", str(registry.get(name, ""))[:1800], "",
                      "== WORLD SOURCE RECORDS NAMING THIS TEXT (nearest first) =="]
            for front in near:
                parts.append(f"- {front['id']}: " + "; ".join(f"{k}: {str(front[k])[:600]}" for k in HELD if front.get(k)))
                note = (front.get("confidence") or {}).get("divergence_note")
                if note:
                    parts.append(f"  note: {str(note)[:600]}")
            parts += ["", "== FILE HEADER (line: text) ==", header(name)]
            path = args.out / f"{key.replace('/', '__')}.txt"
            path.write_text("\n".join(parts) + "\n", encoding="utf-8")
            jobs.append({"key": key, "file": name, "work": work, "author": author, "pack": str(path),
                         "row_ids": [r["row_id"] for r in own], "entries": sorted({r["entry"] for r in own}),
                         "own_voice": any(r["role"] == "tradition" for r in own), "records": sum(use[name].values()),
                         "worlds": sorted(use[name]), "kilobytes": (TEXTS / name).stat().st_size // 1000})
    jobs.sort(key=lambda j: (not j["own_voice"], -j["records"], j["key"]))
    (args.out / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(jobs), "works in", len({j["file"] for j in jobs}), "texts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
