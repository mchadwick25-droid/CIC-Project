"""Build the Library release: one relational file joined from what the repository already holds. No model is called.

  python Sandbox/library-release/build.py <release.sqlite>            build it
  python Sandbox/library-release/build.py --dump <release.sqlite>     print it as SQL that PostgreSQL also accepts

Nothing is written back to the layers it reads, and nothing is typed here that a layer already states.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "library-context")]
import store
import words

CONTEXT = store.REPO / "Build" / "Ministry" / "Features" / "Library-Context"
MAP = store.REPO / "cic" / "corpus-map"
CENSUS = store.REPO / "cic-website" / "data" / "world-census.json"
QUESTIONS = store.REPO / "Build" / "Ministry" / "Features" / "Question-Coverage" / "Repository"
COVERAGE = store.REPO / "Build" / "Ministry" / "Features" / "Question-Coverage" / "Coverage-Maps"
CANON = store.REPO / "engine" / "canon" / "records" / "canon_question"
WORLDS = store.REPO / "records"
SIDECARS = store.REPO / "Build" / "worlds"
RESERVED = "C14.S9"        # the safety question: never linked, never answered from here
VOICE = {"text": "witness", "editor": "editor", "other_source": "other held text", "inference": "our inference"}
CENSUS_KIND = {"person": "person", "major-council": "council"}
NAME = re.compile(r"[A-Za-z0-9][\w\-.]*\.(?:txt|xml)")
LINES = re.compile(r"lines?\s+(\d{1,6})(?:\s*[-–]\s*(\d{1,6}))?")
SERIAL = re.compile(r"(?:^|[-_])(?:v|t|vol|tomus|tome|bd|pt|part|pars|no|n|knj)(\d+)", re.I)
COMMON = frozenset(words.fold("the and with from latin greek english translation translated letter letters work works book books edition "
                              "fragments against part opera omnia select other text tract sermon sermons homily homilies history life "
                              "acts saint volume").split())


def read_yaml(path: Path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)


def _measure(name: str) -> tuple[str, str, int]:
    raw = store.data(name)
    return name, hashlib.sha256(raw).hexdigest(), raw.count(b"\n") + 1


def title_words(title: str, author: str) -> frozenset[str]:
    own = {w[:6] for w in words.fold(author.replace("-", " ")).split()}
    return frozenset(w[:6] for w in words.fold(re.sub(r"\(.*?\)", "", title)).split()
                     if len(w) > 3 and w not in COMMON and not w.isdigit()) - own


def alike(a: tuple[str, frozenset], b: tuple[str, frozenset]) -> bool:
    """Two catalogue rows by one author whose titles agree. Volumes of one serial are not editions of one work."""
    (file_a, title_a), (file_b, title_b) = a, b
    if file_a == file_b or not title_a or not title_b:
        return False
    if file_a.split("_")[0] == file_b.split("_")[0] and SERIAL.findall(file_a) and SERIAL.findall(file_b) \
            and SERIAL.findall(file_a) != SERIAL.findall(file_b):
        return False
    return len(title_a & title_b) / min(len(title_a), len(title_b)) >= 0.6


class Release:
    def __init__(self) -> None:
        self.rows: dict[str, list[tuple]] = defaultdict(list)
        self.things: set[str] = set()
        self.editions: dict[str, str] = {}

    def thing(self, thing_id: str, kind: str, label: str, state: str, origin: Path) -> None:
        if thing_id not in self.things:
            self.things.add(thing_id)
            self.rows["thing"].append((thing_id, kind, " ".join(str(label).split()), state, self.at(origin)))

    def relate(self, a: str, kind: str, b: str, origin: Path, detail: str = "", confidence: str | None = None, state: str = "held") -> None:
        self.rows["relation"].append((a, kind, b, detail, confidence, state, self.at(origin)))

    def cite(self, thing_id: str, name: str, first: int, last: int) -> None:
        if name in self.editions:
            self.rows["citation"].append((thing_id, self.editions[name], first, max(first, last)))

    @staticmethod
    def at(path: Path) -> str:
        return str(path.relative_to(store.REPO))


def add_editions(out: Release, register: dict) -> None:
    ids = {e["file"]: k for k, e in register["editions"].items()}
    with ProcessPoolExecutor(4) as pool:
        for name, digest, count in pool.map(_measure, store.names(), chunksize=20):
            if name not in ids:
                raise SystemExit(f"{name} has no permanent identity; run library-context/identity.py mint")
            out.editions[name] = ids[name]
            out.rows["edition"].append((ids[name], name, digest, store.languages(name), count))


def add_map(out: Release) -> None:
    authors: dict[str, list] = defaultdict(list)
    placed: dict[tuple, str] = {}
    for path in sorted(MAP.glob("*.yaml")):
        if path.name[0].isupper():
            continue
        for row in read_yaml(path).get("works") or []:
            rid, file = f"MR:{row['row_id']}", row["source_file"]
            if file not in out.editions:
                continue
            if rid not in out.things:
                out.thing(rid, "map_row", row["work"], row["confidence"], path)
                out.thing(f"author:{row['author']}", "author", row["author"].replace("-", " "), "assigned", path)
                out.relate(rid, "in edition", out.editions[file], path, str(row.get("locus") or "")[:300])
                out.relate(rid, "written by", f"author:{row['author']}", path)
                first = placed.setdefault((file, row["work"], row["author"], str(row.get("locus"))), rid)
                if first != rid:
                    out.relate(rid, "same work placed again", first, path)
                authors[row["author"]].append((rid, (file, title_words(row["work"], row["author"]))))
            out.relate(rid, "stands to tradition", f"CFT:{path.stem}", path, row["role"], None)
    for rows in authors.values():
        for (a, x), (b, y) in combinations(rows, 2):
            if alike(x, y):
                out.relate(a, "may be the same work as", b, HERE / "build.py", "same author, matching titles", None, "proposed")
    path = MAP / "WORKS.yaml"
    stems = {name.rsplit(".", 1)[0]: name for name in out.editions}
    for work in read_yaml(path)["works"]:
        wid = f"W:{work['work_id']}"
        out.thing(wid, "known_work", work["title"], "hand-made", path)
        for form in work["expressions"]:
            for item in form.get("items") or []:
                stem = re.sub(r"\.(txt|xml)$", "", str(item).removeprefix("cic:").split(":")[0])
                if stem in stems:
                    out.relate(wid, "carried by", out.editions[stems[stem]], path, str(item))


def add_context(out: Release, register: dict) -> None:
    states = json.loads((CONTEXT / "Manifest.json").read_text(encoding="utf-8"))["works"]
    for wid, held in register["works"].items():
        path = CONTEXT / "candidates" / f"{held['record']}.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        state = states.get(held["record"], {}).get("state", "unknown")
        out.thing(wid, "work", record["title"], state, path)
        out.relate(wid, "in edition", held["edition"], path, f"lines {record['work_lines'][0]}-{record['work_lines'][1]}")
        for row in record["row_ids"]:
            out.relate(wid, "catalogued as", f"MR:{row}", path)
        for c in record["claims"]:
            cid = f"{wid}/{c['id']}"
            out.thing(cid, "claim", f"{c['field']} of {record['title']}", state, path)
            out.rows["statement"].append((cid, wid, c["field"], c["statement"], VOICE[c["basis"]], c["confidence"], None, None))
            for a in c["anchors"]:
                out.cite(cid, a.get("file", record["file"]), a["line"], a["line"] + 2)
        for n, g in enumerate(record["gaps"], 1):
            gid = f"{wid}/gap-{g['field']}"
            out.thing(gid, "gap", f"{g['field']} of {record['title']}", state, path)
            if n == 1 or g["field"] not in {x["field"] for x in record["gaps"][:n - 1]}:
                out.rows["statement"].append((gid, wid, g["field"], f"Not found. Looked in: {g['looked_in']}", "our description", None, None, None))
        for p in record["passages"]:
            pid = f"{wid}/{p['id']}"
            out.thing(pid, "passage", p["label"], state, path)
            out.rows["statement"].append((pid, wid, "passage", p["establishes"], "our description", None, p["speaker"], p["limit"]))
            out.cite(pid, record["file"], *p["lines"])
            for q in p.get("questions", []):
                out.relate(pid, "bears on", f"Q:{q}", path)


def _plain(text: str) -> str:
    return re.sub(r"\W+", " ", text.lower()).strip()


def add_questions(out: Release) -> None:
    """The founding questions and their cells, the sub-questions, and where a wording of one is the other."""
    canon = {}
    for path in sorted(CANON.glob("*.md")):
        head = yaml.load(path.read_text(encoding="utf-8").split("---")[1], Loader=yaml.CSafeLoader)
        cid = f"CQ:{head['id'].rsplit('.', 1)[-1]}"
        out.thing(cid, "canon_question", head["text"], head["canon_status"], path)
        out.thing(f"CELL:{head['cell']}", "canon_cell", head["cell"], "held", path)
        out.relate(cid, "in cell", f"CELL:{head['cell']}", path)
        canon[_plain(head["text"])] = cid
    asked = defaultdict(list)
    for path in sorted(QUESTIONS.glob("0[78]-*.yaml")):
        held = read_yaml(path)
        for q in held.get("subquestions") or held.get("splits"):
            out.thing(f"Q:{q['id']}", "question", q["label"], "held", path)
            if q.get("parent"):
                out.relate(f"Q:{q['id']}", "part of", f"Q:{q['parent']}", path)
            for wording in q.get("ids") or []:
                asked[wording].append(q["id"])
    for path in sorted(QUESTIONS.glob("0[1-6]-*.yaml")):
        held = read_yaml(path)
        for w in held.get("questions") or held.get("additions") or []:
            cell = re.match(r"CANON ([CF]\d?-[IEPT])", str(w.get("ref") or ""))
            for q in asked.get(w["id"], []):
                if cell and q != RESERVED:
                    out.relate(f"Q:{q}", "touches cell", f"CELL:{cell[1]}", path, w["id"])
                if (cid := canon.get(_plain(str(w.get("t"))))) and q != RESERVED:
                    out.relate(cid, "asked within", f"Q:{q}", path, w["id"])


def _cited(value):
    if isinstance(value, dict):
        if value.get("file") and value.get("lines"):
            if found := re.search(r"(\d+)(?:\s*[-–]\s*(\d+))?", str(value["lines"])):
                yield str(value["file"]).split("/")[-1], int(found[1]), int(found[2] or found[1])
        for v in value.values():
            yield from _cited(v)
    elif isinstance(value, list):
        for v in value:
            yield from _cited(v)


def add_census(out: Release) -> None:
    census = json.loads(CENSUS.read_text(encoding="utf-8"))
    for m in census["movements"]:
        tid = f"CFT:{m['id']}"
        out.thing(tid, CENSUS_KIND.get(m.get("kind"), "tradition"), m["name"], str(m.get("reviewStatus") or m["status"]), CENSUS)
        out.thing(f"ERA:{m['era']}", "era", f"Era {m['era']}", "held", CENSUS)
        out.relate(tid, "in era", f"ERA:{m['era']}", CENSUS, str(m.get("dates") or ""))
        for name, first, last in _cited(m):
            out.cite(tid, name, first, last)
        if m.get("toldWithin"):
            for host in m["toldWithin"] if isinstance(m["toldWithin"], list) else [m["toldWithin"]]:
                out.relate(tid, "told within", f"CFT:{host if isinstance(host, str) else host.get('id')}", CENSUS)
    for e in census["edges"]:
        eid = f"CFT-link:{e['id']}"
        out.thing(eid, "tradition_link", e["note"], "held", CENSUS)
        out.relate(f"CFT:{e['from']}", e["type"], f"CFT:{e['to']}", CENSUS, eid, e["confidence"])
        for name, first, last in _cited(e):
            out.cite(eid, name, first, last)


def add_worlds(out: Release) -> None:
    heads, held_in = [], {}
    for path in sorted(WORLDS.rglob("*.md")):
        if path.relative_to(WORLDS).parts[0] in ("fix", "worlds"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        parts = text.split("\n---", 1)
        head = yaml.load(parts[0].removeprefix("---"), Loader=yaml.CSafeLoader) if text.startswith("---") and len(parts) == 2 else {}
        if not all(head.get(k) for k in ("id", "record_type", "status")):
            continue
        named = [(m[0], LINES.search(text[m.end():m.end() + 90])) for m in NAME.finditer(text) if m[0] in out.editions]
        if head["record_type"] == "source":
            held_in[head["id"]] = {name for name, _ in named}
        heads.append((path, head, [(name, n) for name, n in named if n]))
    census = {w["world_id"]: w["census_id"] for w in map(read_yaml, sorted((WORLDS / "worlds").glob("*.yaml")))}
    for path, head, places in heads:
        rid = head["id"]
        out.thing(rid, "world_record", f"{head['record_type']}: {rid.rsplit('.', 1)[-1].replace('-', ' ')}", head["status"], path)
        for name, n in places:
            out.cite(rid, name, int(n[1]), int(n[2] or n[1]))
        note, sure = head.get("use_note") or {}, head.get("confidence")
        level = str((sure if isinstance(sure, dict) else {}).get("formation_confidence") or "").strip(". ")
        out.rows["statement"].append((rid, rid, head["record_type"], " ".join(str(note.get("means") or "").split()), "our description",
                                      level or None, None, "; ".join(str(x) for x in note.get("not_for") or []) or None))
        out.relate(rid, "of tradition", f"CFT:{census.get(head.get('world_id'))}", path)
        for cell in head.get("canon_cells") or []:
            out.relate(rid, "answers", f"CELL:{cell}", path)
        for source in head.get("sources") or []:
            if isinstance(source, dict):
                for name in sorted(held_in.get(source.get("source_id"), ())):
                    out.relate(rid, "rests on", out.editions[name], path, " ".join(str(source.get("locus") or "").split()))


def _hits(value):
    """Every place a coverage cell names as file and line, with the words it kept."""
    if isinstance(value, dict):
        if value.get("file") and re.search(r"\d", str(value.get("line") or value.get("lines") or "")):
            yield (str(value["file"]).split("/")[-1], [int(n) for n in re.findall(r"\d+", str(value.get("line") or value["lines"]))[:2]],
                   " ".join(str(value.get("snippet") or value.get("text") or "").split()))
        for v in value.values():
            yield from _hits(v)
    elif isinstance(value, list):
        for v in value:
            yield from _hits(v)


def add_coverage(out: Release) -> None:
    """What the coverage maps and the reviewed answer lists already say of each tradition and sub-question."""
    tradition = {p.name: next((r[2] for r in out.rows["relation"] if r[1] == "of tradition" and r[0].startswith(p.name + ".")), None)
                 for p in WORLDS.iterdir() if p.is_dir()}
    for path in sorted(COVERAGE.glob("C*-coverage.json")):
        cluster, held = path.name.split("-")[0], json.loads(path.read_text(encoding="utf-8"))
        for code, world in (held.get("worlds") or {}).items():
            cells = world.get("cells", world) if isinstance(world, dict) else {}
            for part, cell in cells.items() if isinstance(cells, dict) else ():
                q = f"{cluster}.{part}"
                if f"Q:{q}" not in out.things or q == RESERVED or not isinstance(cell, dict) or not tradition.get(code):
                    continue
                layer = str(cell.get("layer") or cell.get("layer_best") or "not stated")
                out.relate(tradition[code], "coverage of", f"Q:{q}", path, f"{layer}. {' '.join(str(cell.get('note') or '').split())}".strip())
                for rid in sorted(set(re.findall(rf"\b{code}\.[a-z\-]+\.[a-z0-9\-]+", json.dumps(cell.get("records") or [])))):
                    out.relate(rid, "bears on", f"Q:{q}", path, "coverage map", None, "coverage map")
                for n, (name, lines, words_kept) in enumerate(_hits(cell), 1):
                    if name in out.editions:
                        hit = f"HIT:{code}.{q}.{n}"
                        out.thing(hit, "search_hit", words_kept[:300] or f"{name} line {lines[0]}", "coverage map", path)
                        out.cite(hit, name, lines[0], lines[-1] if lines[0] <= lines[-1] <= lines[0] + 400 else lines[0])
                        out.relate(hit, "bears on", f"Q:{q}", path, "", None, "coverage map")
                        out.relate(hit, "found for", tradition[code], path, "", None, "coverage map")
    for path in sorted(SIDECARS.glob("*/build/*_Answers_Sidecar.yaml")):
        held = read_yaml(path)
        for q, cell in held["subquestions"].items():
            for rid in cell.get("records") or []:
                if q != RESERVED:
                    out.relate(rid, "bears on", f"Q:{q}", path, "answer list", None, "reviewed" if held.get("reviewed") else "held")


def add_sections(out: Release) -> None:
    for path in sorted((CONTEXT / "navigation" / "maps").glob("*.json")):
        held = json.loads(path.read_text(encoding="utf-8"))
        if held["file"] in out.editions:
            out.rows["section"] += [(out.editions[held["file"]], s[0], s[2], s[3], s[4]) for s in held["sections"]]


def build(target: Path) -> dict[str, int]:
    register = json.loads((CONTEXT / "Identity.json").read_text(encoding="utf-8"))
    out = Release()
    add_editions(out, register)
    add_census(out)
    add_questions(out)
    add_map(out)
    add_context(out, register)
    add_worlds(out)
    add_coverage(out)
    add_sections(out)
    known = out.things | set(out.editions.values())
    loose = [r for r in out.rows["relation"] if r[0] not in known or r[2] not in known]
    out.rows["relation"] = [r for r in out.rows["relation"] if r[0] in known and r[2] in known]
    counts = {name: len(rows) for name, rows in out.rows.items()}
    print_of = hashlib.sha256(json.dumps({k: sorted(map(repr, v)) for k, v in out.rows.items()}, sort_keys=True).encode()).hexdigest()
    out.rows["release"] = [("content_sha256", print_of), ("relations_left_out_for_a_missing_end", str(len(loose)))]
    target.unlink(missing_ok=True)
    db = sqlite3.connect(target)
    db.executescript((HERE / "schema.sql").read_text(encoding="utf-8"))
    for name, rows in out.rows.items():
        db.executemany(f"INSERT INTO {name} VALUES ({','.join('?' * len(rows[0]))})", sorted(set(rows), key=repr))
    db.commit()
    db.close()
    return {**counts, "left out": len(loose)}


def dump(target: Path) -> None:
    db = sqlite3.connect(target)
    print((HERE / "schema.sql").read_text(encoding="utf-8"))
    for table in ("release", "edition", "thing", "statement", "citation", "section", "relation"):
        for row in db.execute(f"SELECT * FROM {table}"):
            print(f"INSERT INTO {table} VALUES ({', '.join('NULL' if v is None else str(v) if isinstance(v, int) else chr(39) + v.replace(chr(39), chr(39) * 2) + chr(39) for v in row)});")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("release", type=Path)
    parser.add_argument("--dump", action="store_true")
    args = parser.parse_args(argv)
    if args.dump:
        dump(args.release)
    else:
        print(json.dumps(build(args.release)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
