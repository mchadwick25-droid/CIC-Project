#!/usr/bin/env python3
"""Shelf leads: Library texts that mention a census entry but sit off its shelf.

A builder's tool for the brief researcher. For one census entry it gathers
the name forms the repository already holds for that entry, searches every
vendored text for them, drops the files already shelved on the entry in
cic/corpus-map/, and prints what is left, ranked by hits. Each lead names
where the file is shelved now (or that it is unshelved), the hits per name
form, and the first passages with their file line numbers and text.

A lead is a place to open, never a finding. Whether a passage belongs on the
entry's shelf, and under which role, is the researcher's reading; a lead that
holds becomes a staging row by hand (cic/corpus-map/README.md).

NAME FORMS come only from data in the repository, each printed with where it
came from:
  entry      the entry's own name, shortName, informalName, and its world
             name and subtitle, in cic-website/data/world-census.json
  other      rows for the entry in cic-website/data/search-names.json
  author     the census `people` name given for each author slug whose works
             sit on the entry's shelf with role `tradition`
  person     the entry's own `people` names, the census entries those
             `people` point to, and the person entries told within it
Extra forms come from --form; --exclude drops a form, case-insensitively.
A form ending in `*` matches any ending of its last word, for inflected
languages: `Donatist*` finds Donatistae and Donatistarum.

MATCHING. The full-text index (cic/texts/INDEX.sqlite, built by
corpus_index.py --build) narrows the files to read. Counts and passages come
from reading each candidate file itself: a form matches as whole words, in
its own case or in capitals, with any run of spaces, line breaks or
punctuation between its words. A passage in a plain-text file's intake header
(cic/texts/INTAKE.md) is labelled `header`: the cataloguer's words, not the
text's, and sometimes the only readable mention in a garbled print. Body
passages are shown before header ones. XML markup is blanked before matching, so
line numbers are the file's own. --ignore-case matches any case.

Usage:
  python cic/engine/shelf_leads.py ENTRY
  python cic/engine/shelf_leads.py ENTRY --form "Vaudois" --form "Valdens*" --exclude "Brethren"
  python cic/engine/shelf_leads.py ENTRY --forms-only
  python cic/engine/shelf_leads.py ENTRY --limit 40 --passages 5
"""
from __future__ import annotations

import argparse
import bisect
import json
import re
import sqlite3
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus_structure as cs  # noqa: E402
from yaml_unique import load_unique  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
TEXTS_DIR = REPO_ROOT / "cic" / "texts"
MAP_DIR = REPO_ROOT / "cic" / "corpus-map"
DB_PATH = TEXTS_DIR / "INDEX.sqlite"
CENSUS_PATH = REPO_ROOT / "cic-website" / "data" / "world-census.json"
SEARCH_NAMES_PATH = REPO_ROOT / "cic-website" / "data" / "search-names.json"

_WORD = re.compile(r"\w+")
_DIV_ID = re.compile(r"<div[1-9]?\b[^>]*\bid=\"([^\"]*)\"")
_EXCERPT_RADIUS = 110
_HEADER_RULE = re.compile(r"^(-{3,}|_{3,})\s*$")


@dataclass
class Form:
    text: str
    origins: list[str] = field(default_factory=list)
    files: int = 0
    hits: int = 0


@dataclass
class Lead:
    file: str
    shelved_on: list[str]
    hits: dict[str, int]
    passages: list[dict]

    @property
    def total(self) -> int:
        return sum(self.hits.values())


def _add(forms: dict[str, Form], text: str | None, origin: str) -> None:
    if not isinstance(text, str):
        return
    text = " ".join(text.split())
    if not _WORD.search(text):
        return
    key = text.casefold()
    if key not in forms:
        forms[key] = Form(text)
    if origin not in forms[key].origins:
        forms[key].origins.append(origin)


def load_census(path: Path = CENSUS_PATH) -> dict[str, dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return {m["id"]: m for m in data.get("movements") or [] if m.get("id")}


def load_shelves(map_dir: Path = MAP_DIR) -> dict[str, list[dict]]:
    """Every generated bucket: census id -> its shelf rows."""
    shelves = {}
    for bucket in sorted(map_dir.glob("*.yaml")):
        data = load_unique(bucket.read_text(encoding="utf-8")) or {}
        if not isinstance(data, dict) or "works" not in data:
            continue
        shelves[bucket.stem] = [w for w in data.get("works") or [] if w.get("source_file")]
    return shelves


def name_forms(entry_id: str, census: dict[str, dict], shelves: dict[str, list[dict]],
               search_names_path: Path = SEARCH_NAMES_PATH) -> dict[str, Form]:
    entry = census[entry_id]
    forms: dict[str, Form] = {}

    for key in ("name", "shortName", "informalName"):
        _add(forms, entry.get(key), f"entry {key}")
    world = entry.get("entry") or {}
    for key in ("worldName", "subtitle"):
        _add(forms, world.get(key), f"entry {key}")

    if search_names_path.exists():
        rows = json.loads(search_names_path.read_text(encoding="utf-8")).get("rows") or []
        for row in rows:
            if row.get("entry") == entry_id:
                _add(forms, row.get("name"), f"other ({row.get('kind', 'name')})")

    author_names: dict[str, list[str]] = {}
    for m in census.values():
        for p in m.get("people") or []:
            if p.get("author") and p.get("name"):
                author_names.setdefault(p["author"], [])
                if p["name"] not in author_names[p["author"]]:
                    author_names[p["author"]].append(p["name"])
    for row in shelves.get(entry_id, []):
        if row.get("role") == "tradition":
            for name in author_names.get(row.get("author"), []):
                _add(forms, name, f"author {row['author']}")

    for p in entry.get("people") or []:
        _add(forms, p.get("name"), "person (people)")
        ref = census.get(p.get("person") or "")
        if ref:
            for key in ("name", "shortName", "informalName"):
                _add(forms, ref.get(key), f"person {ref['id']}")
    for m in census.values():
        if m.get("toldWithin") == entry_id:
            for key in ("name", "shortName", "informalName"):
                _add(forms, m.get(key), f"person {m['id']} (told within)")
    return forms


def form_pattern(form: str, ignore_case: bool = False) -> re.Pattern:
    words = _WORD.findall(form)
    sep = r"[\W_]+"
    tail = r"\w*" if form.rstrip().endswith("*") else ""
    if ignore_case:
        return re.compile(r"(?<!\w)" + sep.join(map(re.escape, words)) + tail + r"(?!\w)", re.IGNORECASE)
    exact = sep.join(map(re.escape, words))
    upper = sep.join(re.escape(w.upper()) for w in words)
    body = exact if exact == upper else f"(?:{exact}|{upper})"
    return re.compile(r"(?<!\w)" + body + tail + r"(?!\w)")


def _fts_phrase(form: str) -> str:
    phrase = '"' + " ".join(_WORD.findall(form)).replace('"', '""') + '"'
    return phrase + " *" if form.rstrip().endswith("*") else phrase


def candidate_files(form: str, db_path: Path) -> set[str]:
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute("SELECT DISTINCT file FROM passages WHERE passages MATCH ?",
                            (_fts_phrase(form),)).fetchall()
    finally:
        conn.close()
    return {r[0] for r in rows}


def _blank_markup(path: Path, raw: str) -> str:
    if path.suffix != ".xml":
        return raw
    return cs._TAG.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), raw)


def _header_end(path: Path, text: str) -> int:
    """Lines in a plain-text file's intake header (cic/texts/INTAKE.md), 0 if none."""
    if path.suffix == ".xml" or not text.startswith("Title:"):
        return 0
    for i, line in enumerate(text.split("\n")):
        if not line.strip() or _HEADER_RULE.match(line):
            return i
    return 0


def _locus(path: Path, raw: str, offset: int, line_no: int, header_lines: int = 0) -> str:
    if line_no <= header_lines:
        return "header"
    if path.suffix == ".xml":
        last = None
        for m in _DIV_ID.finditer(raw, 0, offset):
            last = m.group(1)
        return last or "whole-file"
    return f"line{line_no}"


def _excerpt(line: str, start: int, end: int) -> str:
    a = max(0, start - _EXCERPT_RADIUS)
    b = min(len(line), end + _EXCERPT_RADIUS)
    text = line[a:b]
    if a > 0:
        text = "…" + text
    if b < len(line):
        text = text + "…"
    return text


def scan_file(path: Path, patterns: dict[str, re.Pattern], max_passages: int) -> tuple[dict[str, int], list[dict]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    text = _blank_markup(path, raw)
    header_lines = _header_end(path, text)
    line_starts = [0] + [m.end() for m in re.finditer("\n", text)]
    hits: dict[str, int] = {}
    found = []
    for key, pat in patterns.items():
        for m in pat.finditer(text):
            hits[key] = hits.get(key, 0) + 1
            found.append((m.start(), m.end(), key))
    header_end = line_starts[header_lines] if header_lines < len(line_starts) else len(text)
    found.sort(key=lambda f: (f[0] < header_end, f[0]))
    passages = []
    seen_lines = set()
    for start, end, key in found:
        if len(passages) >= max_passages:
            break
        idx = bisect.bisect_right(line_starts, start) - 1
        if idx in seen_lines:
            continue
        seen_lines.add(idx)
        line_start = line_starts[idx]
        line_end = text.find("\n", line_start)
        line = text[line_start:line_end if line_end != -1 else len(text)]
        rel_s, rel_e = start - line_start, min(end - line_start, len(line))
        shown = _excerpt(line, rel_s, rel_e)
        if path.suffix == ".xml":
            shown = cs._unescape(shown)
        passages.append({
            "line": idx + 1,
            "locus": _locus(path, raw, start, idx + 1, header_lines),
            "form": key,
            "text": " ".join(shown.split()),
        })
    return hits, passages


def find_leads(entry_id: str, *, extra_forms: list[str] = (), exclude: list[str] = (),
               ignore_case: bool = False, max_passages: int = 3,
               db_path: Path = DB_PATH, texts_dir: Path = TEXTS_DIR, map_dir: Path = MAP_DIR,
               census_path: Path = CENSUS_PATH,
               search_names_path: Path = SEARCH_NAMES_PATH) -> tuple[dict[str, Form], list[Lead]]:
    census = load_census(census_path)
    if entry_id not in census:
        raise SystemExit(f"{entry_id!r} is not a census id in {census_path}")
    if not db_path.exists():
        raise SystemExit(f"{db_path} does not exist yet - run corpus_index.py --build first")
    shelves = load_shelves(map_dir)
    forms = name_forms(entry_id, census, shelves, search_names_path)
    for f in extra_forms:
        _add(forms, f, "command line")
    for f in exclude:
        forms.pop(" ".join(f.split()).casefold(), None)

    on_shelf = {w["source_file"] for w in shelves.get(entry_id, [])}
    shelved_on: dict[str, set[str]] = {}
    for cid, rows in shelves.items():
        for w in rows:
            shelved_on.setdefault(w["source_file"], set()).add(f"{cid} ({w.get('role', '?')})")

    patterns = {k: form_pattern(f.text, ignore_case) for k, f in forms.items()}
    forms_in: dict[str, list[str]] = {}
    for key, f in forms.items():
        for name in candidate_files(f.text, db_path) - on_shelf:
            forms_in.setdefault(name, []).append(key)

    leads = []
    for name in sorted(forms_in):
        path = texts_dir / name
        if not path.is_file():
            continue
        hits, passages = scan_file(path, {k: patterns[k] for k in forms_in[name]}, max_passages)
        if not hits:
            continue
        for key, n in hits.items():
            forms[key].files += 1
            forms[key].hits += n
        leads.append(Lead(name, sorted(shelved_on.get(name, [])), hits, passages))
    leads.sort(key=lambda lead: (-lead.total, -len(lead.hits), lead.file))
    return forms, leads


def render(entry_id: str, forms: dict[str, Form], leads: list[Lead], limit: int, forms_only: bool) -> str:
    out = [f"Shelf leads for {entry_id}: texts off its shelf that name it. Leads to open, not findings.", ""]
    out.append(f"Name forms ({len(forms)}), with off-shelf files and hits:")
    width = max((len(f.text) for f in forms.values()), default=4)
    for f in sorted(forms.values(), key=lambda f: (-f.hits, f.text.casefold())):
        out.append(f"  {f.text:<{width}}  {f.files:>5} files  {f.hits:>7} hits   [{'; '.join(f.origins)}]")
    out.append("")
    if forms_only:
        return "\n".join(out)
    out.append(f"{len(leads)} off-shelf file(s) match; showing {min(limit, len(leads))}, ranked by hits.")
    for i, lead in enumerate(leads[:limit], 1):
        out.append("")
        out.append(f"{i}. {lead.file}  ({lead.total} hits)")
        out.append(f"   shelved on: {', '.join(lead.shelved_on) if lead.shelved_on else 'unshelved'}")
        counts = ", ".join(f"{forms[k].text} {n}" for k, n in sorted(lead.hits.items(), key=lambda kv: -kv[1]))
        out.append(f"   hits: {counts}")
        for p in lead.passages:
            out.append(f"   line {p['line']} [{p['locus']}] {p['text']}")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Library texts that name a census entry but are not on its shelf.")
    ap.add_argument("entry", help="census movement id, e.g. the-waldensian-movement")
    ap.add_argument("--form", action="append", default=[], help="an extra name form to search (repeatable)")
    ap.add_argument("--exclude", action="append", default=[], help="drop a name form (repeatable)")
    ap.add_argument("--ignore-case", action="store_true", help="match a form in any case")
    ap.add_argument("--limit", type=int, default=25, help="leads to print (default 25)")
    ap.add_argument("--passages", type=int, default=3, help="passages per lead (default 3)")
    ap.add_argument("--forms-only", action="store_true", help="print the name forms and their counts only")
    args = ap.parse_args(argv)
    forms, leads = find_leads(args.entry, extra_forms=args.form, exclude=args.exclude,
                              ignore_case=args.ignore_case, max_passages=args.passages)
    print(render(args.entry, forms, leads, args.limit, args.forms_only))
    return 0


if __name__ == "__main__":
    sys.exit(main())
