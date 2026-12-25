"""Context records for Library works: check them against the texts, and print the readable sheet.

One JSON record per work. Every claim and passage points to words in a held text, and `check` finds those
words at the line given. The readable sheet is generated from the record and never edited by hand.

  python Sandbox/library-context/sheets.py check [path ...]
  python Sandbox/library-context/sheets.py show <record.json>
  python Sandbox/library-context/sheets.py find <words or question id>
  python Sandbox/library-context/sheets.py stats
"""
from __future__ import annotations

import argparse
import functools
import html
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
TEXTS = REPO / "cic" / "texts"
RECORDS = REPO / "Build" / "Ministry" / "Features" / "Library-Context" / "candidates"
QUESTIONS = REPO / "Build" / "Ministry" / "Features" / "Question-Coverage" / "Repository"

SCHEMA_VERSION = 1
FIELDS = {
    "authorship": "Who wrote it", "date": "When", "place": "Where", "audience": "To whom",
    "occasion": "Why it was written", "genre": "What kind of writing", "perspective": "Whose view it gives",
    "language": "Original language", "edition": "This edition", "transmission": "How the text reached us",
    "dependency": "What it draws on", "relationship": "Links to other people and works",
    "caution": "Read with care", "uncertainty": "What is disputed or unsure",
}
REQUIRED = ("authorship", "date", "audience", "occasion", "genre", "perspective", "language", "edition")
BASES = {"text": "the work itself", "editor": "the edition's editor or translator",
         "other_source": "another held text", "inference": "our inference"}
CONFIDENCE = ("Documented", "Widely Accepted", "Dominant Modern Reconstruction", "Contested", "Inferential-Thin")
FACILITATOR_ONLY = frozenset({"C14.S9"})
MAX_WORDS = 35
ANCHOR_REACH = 8
TOP_KEYS = {"schema_version", "work_key", "file", "title", "row_ids", "work_lines", "in_brief", "claims",
            "gaps", "passages", "status"}


def norm(text: str) -> str:
    text = html.unescape(re.sub(r"<[^>]*>", " ", text))
    text = unicodedata.normalize("NFKC", text).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = re.sub(r"[-\u00ad¬]\s*\n\s*", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


@functools.lru_cache(maxsize=6)
def lines_of(name: str) -> tuple[str, ...]:
    return tuple((TEXTS / name).read_text(encoding="utf-8", errors="replace").split("\n"))


@functools.lru_cache(maxsize=1)
def question_ids() -> frozenset[str]:
    text = "\n".join(p.read_text(encoding="utf-8") for p in sorted(QUESTIONS.glob("0[78]-*.yaml")))
    return frozenset(re.findall(r"\bC\d+\.S\d+[a-z]?\b", text)) - FACILITATOR_ONLY


def anchor_problem(anchor: dict, default_file: str, bounds: tuple[int, int] | None = None) -> str | None:
    name = anchor.get("file", default_file)
    if not (TEXTS / name).is_file():
        return f"no such text {name}"
    line, words = anchor.get("line"), anchor.get("words", "")
    if not isinstance(line, int) or not 1 <= line <= len(lines_of(name)):
        return f"line {line} is outside {name}"
    if len(words.split()) < 3 and len(words) < 12:
        return f"anchor too short: {words!r}"
    if bounds and not bounds[0] <= line <= bounds[1]:
        return f"anchor line {line} is outside the passage {bounds}"
    window = norm("\n".join(lines_of(name)[line - 1:line - 1 + ANCHOR_REACH]))
    if norm(words) not in window:
        return f"words not found at {name}:{line}: {words[:70]!r}"
    return None


def _text_problem(label: str, value, limit: int = MAX_WORDS) -> list[str]:
    if not isinstance(value, str) or not value.strip():
        return [f"{label}: empty"]
    n = len(value.split())
    return [f"{label}: {n} words, limit {limit}"] if n > limit else []


def problems(record: dict) -> list[str]:
    out: list[str] = []
    if extra := set(record) - TOP_KEYS:
        out.append(f"unknown keys {sorted(extra)}")
    if missing := TOP_KEYS - {"status"} - set(record):
        return out + [f"missing keys {sorted(missing)}"]
    name = record["file"]
    if not (TEXTS / name).is_file():
        return out + [f"no such text {name}"]
    out += _text_problem("in_brief", record["in_brief"], 80)
    seen: set[str] = set()
    covered: set[str] = set()
    for c in record["claims"]:
        cid = c.get("id", "?")
        if cid in seen:
            out.append(f"{cid}: repeated id")
        seen.add(cid)
        if extra := set(c) - {"id", "field", "statement", "basis", "confidence", "anchors"}:
            out.append(f"{cid}: unknown keys {sorted(extra)}")
        if c.get("field") not in FIELDS:
            out.append(f"{cid}: field {c.get('field')!r}")
        covered.add(c.get("field"))
        if c.get("basis") not in BASES:
            out.append(f"{cid}: basis {c.get('basis')!r}")
        if c.get("confidence") not in CONFIDENCE:
            out.append(f"{cid}: confidence {c.get('confidence')!r}")
        if c.get("basis") == "inference" and c.get("confidence") == "Documented":
            out.append(f"{cid}: an inference cannot be Documented")
        out += _text_problem(cid, c.get("statement"))
        if not c.get("anchors"):
            out.append(f"{cid}: no anchor")
        out += [f"{cid}: {p}" for a in c.get("anchors", []) if (p := anchor_problem(a, name))]
    for g in record["gaps"]:
        if g.get("field") not in FIELDS or not g.get("looked_in"):
            out.append(f"gap {g}: needs a known field and looked_in")
        covered.add(g.get("field"))
    if missing := [f for f in REQUIRED if f not in covered]:
        out.append(f"neither a claim nor a gap for {missing}")
    for p in record["passages"]:
        pid = p.get("id", "?")
        if pid in seen:
            out.append(f"{pid}: repeated id")
        seen.add(pid)
        if extra := set(p) - {"id", "label", "ref", "lines", "anchor", "speaker", "questions", "establishes", "limit", "read_with"}:
            out.append(f"{pid}: unknown keys {sorted(extra)}")
        span = p.get("lines")
        if not (isinstance(span, list) and len(span) == 2 and all(isinstance(n, int) for n in span)
                and 1 <= span[0] <= span[1] <= len(lines_of(name))):
            out.append(f"{pid}: lines {span}")
            continue
        if issue := anchor_problem(p.get("anchor", {}), name, tuple(span)):
            out.append(f"{pid}: {issue}")
        for key, limit in (("label", 14), ("speaker", 20), ("establishes", MAX_WORDS), ("limit", MAX_WORDS)):
            out += _text_problem(f"{pid}.{key}", p.get(key), limit)
        if bad := set(p.get("questions", [])) - question_ids():
            out.append(f"{pid}: unknown questions {sorted(bad)}")
    return out


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def sheet(record: dict) -> str:
    out = [f"# {record['title']}", "", record["in_brief"], ""]
    by_field: dict[str, list[dict]] = {}
    for c in record["claims"]:
        by_field.setdefault(c["field"], []).append(c)
    gaps = {g["field"]: g for g in record["gaps"]}
    for field, heading in FIELDS.items():
        if field not in by_field and field not in gaps:
            continue
        out.append(f"## {heading}")
        for c in by_field.get(field, []):
            where = ", ".join(f"{a.get('file', record['file'])}:{a['line']}" for a in c["anchors"])
            out.append(f"- {c['statement']} ({c['confidence']}; from {BASES[c['basis']]}; {where})")
        if field in gaps:
            out.append(f"- Not found. Looked in: {gaps[field]['looked_in']}")
        out.append("")
    if record["passages"]:
        out.append("## Where to look")
        for p in record["passages"]:
            asked = f" Questions: {', '.join(p['questions'])}." if p.get("questions") else ""
            out += [f"- **{p['label']}** ({p.get('ref') or 'no printed number'}, lines {p['lines'][0]}-{p['lines'][1]}). "
                    f"Speaker: {p['speaker']}. {p['establishes']} *Limit:* {p['limit']}{asked}"]
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Check and read the Library's context records.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check").add_argument("paths", nargs="*", type=Path)
    sub.add_parser("show").add_argument("path", type=Path)
    sub.add_parser("find").add_argument("query")
    sub.add_parser("stats")
    args = parser.parse_args(argv)
    if args.command == "show":
        print(sheet(load(args.path)))
        return 0
    if args.command == "check":
        paths = args.paths or sorted(RECORDS.rglob("*.json"))
        bad = 0
        for path in paths:
            try:
                found = problems(load(path))
            except (ValueError, KeyError, TypeError, AttributeError) as error:
                found = [f"cannot read: {type(error).__name__}: {error}"]
            bad += bool(found)
            for issue in found:
                print(f"{path.name}: {issue}")
        print(f"{len(paths)} record(s), {bad} with problems")
        return 1 if bad else 0
    paths = sorted(RECORDS.rglob("*.json"))
    if args.command == "find":
        wanted = args.query.lower().split()
        for path in paths:
            record = load(path)
            for item in record["passages"] + record["claims"]:
                if all(w in json.dumps(item, ensure_ascii=False).lower() for w in wanted):
                    span = item.get("lines") or item["anchors"][0]["line"]
                    print(f"{record['title']} | {record['file']}:{span} | {item.get('establishes') or item['statement']}")
        return 0
    fields, passages, claims = Counter(), 0, 0
    files = set()
    for path in paths:
        record = load(path)
        files.add(record["file"])
        claims += len(record["claims"])
        passages += len(record["passages"])
        fields.update(c["field"] for c in record["claims"])
    print(json.dumps({"works": len(paths), "files": len(files), "claims": claims, "passages": passages,
                      "claims_by_field": dict(fields.most_common())}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
