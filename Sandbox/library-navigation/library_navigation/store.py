"""Navigation files on disk: build, read and look up."""
from __future__ import annotations

import hashlib
import json
import statistics
from collections import defaultdict
from pathlib import Path

from . import marked, sections

VERSION = "1.0"
REPO = Path(__file__).resolve().parents[3]
TEXTS = REPO / "cic" / "texts"
OUT = REPO / "Build" / "Ministry" / "Features" / "Library-Context" / "navigation" / "maps"
APPARATUS, REPAIRED, OPEN_END = 1, 2, 4
FIELDS = ["ref", "level", "title", "start_line", "end_line", "words", "flags", "sha1_12"]


def outline_for(path: Path, raw: str) -> tuple[sections.Outline, list[str]]:
    langs = marked.languages(path.name, raw)
    if marked.is_marked(path, raw):
        found = marked.build_marked(raw)
        if found and len(found.sections) >= 2:
            return found, langs
        return sections.build_plain(marked.strip_tags(raw), langs), langs
    return marked.build_curated(path, raw, langs) or sections.build_plain(raw, langs), langs


def _open_ends(outline: sections.Outline) -> set[int]:
    """Sections far longer than their siblings: the next heading was probably not found."""
    if outline.method != "headings":
        return set()
    body = max(outline.evidence.get("words", 0), 1)
    out = {k for k, s in enumerate(outline.sections) if s.apparatus and s.words > max(0.2 * body, 5000)}
    groups = defaultdict(list)
    for k, s in enumerate(outline.sections):
        if not s.apparatus:
            groups[s.level].append(k)
    for ks in groups.values():
        if len(ks) < 5:
            continue
        med = statistics.median(outline.sections[k].words for k in ks)
        out.update(k for k in ks if outline.sections[k].words > max(8 * med, 1500))
    return out


def build_file(path: Path) -> dict:
    data = path.read_bytes()
    raw = data.decode("utf-8", errors="replace")
    outline, langs = outline_for(path, raw)
    open_end = _open_ends(outline)
    rows = []
    for k, s in enumerate(outline.sections):
        flags = APPARATUS * s.apparatus + REPAIRED * s.repaired + OPEN_END * (k in open_end)
        rows.append([s.ref, s.level, s.title, s.start + 1, s.end + 1, s.words, flags, s.sha1[:12]])
    return {"file": path.name, "sha256": hashlib.sha256(data).hexdigest(), "extractor": VERSION, "language": langs,
            "method": outline.method, "grade": outline.grade, "fields": FIELDS, "sections": rows,
            "gaps": outline.gaps, "evidence": outline.evidence}


def dump(record: dict) -> str:
    head = {k: v for k, v in record.items() if k != "sections"}
    body = ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in record["sections"])
    return json.dumps(head, ensure_ascii=False, separators=(",", ":"))[:-1] + ',"sections":[\n' + body + "\n]}\n"


def map_path(name: str, out: Path = OUT) -> Path:
    return out / f"{name}.json"


def current(path: Path, out: Path = OUT) -> bool:
    target = map_path(path.name, out)
    if not target.exists():
        return False
    try:
        old = json.loads(target.read_text(encoding="utf-8"))
    except ValueError:
        return False
    return old["extractor"] == VERSION and old["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()


def write(path: Path, out: Path = OUT) -> dict:
    record = build_file(path)
    out.mkdir(parents=True, exist_ok=True)
    target = map_path(path.name, out)
    temp = target.with_suffix(".tmp")
    temp.write_text(dump(record), encoding="utf-8")
    temp.replace(target)
    return record


def load(name: str, out: Path = OUT) -> dict:
    record = json.loads(map_path(Path(name).name, out).read_text(encoding="utf-8"))
    record["sections"] = [dict(zip(record["fields"], r)) for r in record["sections"]]
    return record


def enclosing(record: dict, line: int) -> list[dict]:
    """The sections that hold a line, outermost first."""
    chain: dict[int, dict] = {}
    for s in record["sections"]:
        if s["start_line"] <= line <= s["end_line"]:
            chain = {lv: x for lv, x in chain.items() if lv < s["level"]}
            chain[s["level"]] = s
    return [chain[lv] for lv in sorted(chain)]


def texts(folder: Path = TEXTS) -> list[Path]:
    return sorted(p for p in folder.iterdir() if p.suffix in (".xml", ".txt"))
