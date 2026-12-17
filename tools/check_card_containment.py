#!/usr/bin/env python3
"""Fail when a curation card, a signpost note or scholar text reaches a package, a voice prompt or reading context.

Curation cards (Sandbox/answering-library/curation_cards/) and signpost notes
(Build/Ministry/Features/Passage-Finding/signposts/) are build-time search aids
for the people building records. The scholarship that signposts passages
(cic/engine/passage_finding/signposts/scholars.py) may point to a passage and
never speak. Nothing a card or note says, and no run of a scholar's own words,
may reach what the program serves. A record holds only source text and our own
reviewed words. Four checks, over the trees that build or serve it:

  names     no file in a live tree names the card code or its output
            (curation_cards, curation-search-only, Reading-Card-Pilot), so no
            compiler, engine module or site page can load a card;
  text      no record, world document, canon file or fixture holds a run of
            SHINGLE words that a stored card holds (its claims, what it says,
            what it is doing, its guards, its questions), so no card line can
            be copied into a record and compiled from there;
  scholars  no record, world document, canon file or fixture holds a run of
            SHINGLE words from a signposting scholar's treatment, and every
            such scholar's file is present to be read;
  manifests no package manifest lists a card file.

Usage:
  check_card_containment.py            exit 1 on any hit
  check_card_containment.py --root DIR check another tree (tests)
  check_card_containment.py --scholar-files   print the scholar files the check reads
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

LIVE_TREES = ("engine", "cic/engine", "cic/corpus-map", "cic/renderings", "cic-poc", "cic-website", "cft-website",
              "records", "packages", "canon", "fixtures", "Build/worlds", "Build/reference")
TEXT_TREES = ("records", "canon", "fixtures", "Build/worlds", "cic/renderings")
CARD_SOURCES = ("Build/Ministry/Features/Answering-From-Sources/Reading-Card-Pilot",
                "Sandbox/answering-library/out/curation_cards",
                "Build/Ministry/Features/Passage-Finding/signposts")
NAMES = re.compile(r"curation_cards|curation-search-only|Reading-Card-Pilot")
SKIP_PARTS = {".git", "node_modules", "__pycache__"}
TEXT_SUFFIXES = {".py", ".md", ".json", ".jsonl", ".yaml", ".yml", ".js", ".mjs", ".ts", ".tsx", ".jsx", ".html",
                 ".css", ".txt", ".toml"}
SHINGLE = 14
CARD_TEXT_FIELDS = ("says", "doing", "who_speaks", "stance", "note")
CARD_LIST_FIELDS = ("not_for", "questions")
_WORD = re.compile(r"[a-z0-9']+")


def words(text: str) -> list[str]:
    return _WORD.findall(text.casefold().replace("’", "'"))


def shingles(text: str) -> set[tuple[str, ...]]:
    w = words(text)
    return {tuple(w[i:i + SHINGLE]) for i in range(len(w) - SHINGLE + 1)}


def card_lines(card: dict) -> list[str]:
    """Every line a card writer composed, in either card shape."""
    lines = [str(card.get(f) or "") for f in CARD_TEXT_FIELDS if isinstance(card.get(f), str)]
    doing = card.get("doing")
    if isinstance(doing, dict):
        lines.append(str(doing.get("toward") or ""))
    for claim in card.get("claims") or []:
        if isinstance(claim, dict):
            lines.append(str(claim.get("text") or ""))
    for name in CARD_LIST_FIELDS:
        lines += [str(x) for x in card.get(name) or [] if isinstance(x, str)]
    return [line for line in lines if len(words(line)) >= SHINGLE]


def load_cards(root: Path) -> list[dict]:
    cards = []
    for source in CARD_SOURCES:
        base = root / source
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.jsonl")):
            for line in path.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(row, dict) and "passage_id" in row and ("claims" in row or "says" in row or "note" in row):
                    cards.append(row)
    return cards


def scholar_stretches(root: Path) -> list[tuple[str, int, int]]:
    """(file, first line, last line) of each signposting scholar's treatment, read from the registry's own source."""
    registry = root / "cic/engine/passage_finding/signposts/scholars.py"
    if not registry.is_file():
        return []
    source = registry.read_text(encoding="utf-8")
    found = re.findall(r'"([^"]+\.txt)",\s*(\d+),\s*(\d+)', source)
    return [(name, int(a), int(b)) for name, a, b in found]


def _hashed_shingles(text: str) -> set[int]:
    w = words(text)
    return {hash(" ".join(w[i:i + SHINGLE])) for i in range(len(w) - SHINGLE + 1)}


def scholar_hits(root: Path) -> list[str]:
    hits, scholar = [], {}
    for name, first, last in scholar_stretches(root):
        path = root / "cic" / "texts" / name
        if not path.is_file():
            hits.append(f"scholars: {name} is not present, so its text cannot be checked")
            continue
        lines = path.read_text(encoding="utf-8").split("\n")[first - 1:last]
        for s in _hashed_shingles("\n".join(lines)):
            scholar.setdefault(s, name)
    if not scholar:
        return hits
    for path in _files(root, TEXT_TREES):
        try:
            found = _hashed_shingles(path.read_text(encoding="utf-8")) & scholar.keys()
        except (UnicodeDecodeError, OSError):
            continue
        if found:
            hits.append(f"scholars: {path.relative_to(root)} holds a run of {SHINGLE} words from {scholar[next(iter(found))]}")
    return hits


def _files(root: Path, trees: tuple[str, ...]):
    for tree in trees:
        base = root / tree
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if path.is_file() and path.suffix in TEXT_SUFFIXES and not SKIP_PARTS & set(path.parts):
                yield path


def check(root: Path) -> list[str]:
    hits = []
    for path in _files(root, LIVE_TREES):
        if path.resolve() == Path(__file__).resolve():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        m = NAMES.search(text)
        if m:
            hits.append(f"names: {path.relative_to(root)} names {m.group(0)}")
    card_shingles: dict[tuple[str, ...], str] = {}
    for card in load_cards(root):
        for line in card_lines(card):
            for s in shingles(line):
                card_shingles.setdefault(s, card["passage_id"])
    if card_shingles:
        for path in _files(root, TEXT_TREES):
            try:
                found = shingles(path.read_text(encoding="utf-8")) & card_shingles.keys()
            except (UnicodeDecodeError, OSError):
                continue
            if found:
                s = sorted(found)[0]
                hits.append(f"text: {path.relative_to(root)} holds card text from {card_shingles[s]}: {' '.join(s)}")
    hits += scholar_hits(root)
    for manifest in (root / "packages").glob("*/*/manifest.json") if (root / "packages").is_dir() else []:
        try:
            files = json.loads(manifest.read_text(encoding="utf-8")).get("files") or {}
        except json.JSONDecodeError:
            continue
        for name in files:
            if NAMES.search(name) or "curation" in name:
                hits.append(f"manifests: {manifest.relative_to(root)} lists {name}")
    return hits


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", default=str(REPO))
    parser.add_argument("--scholar-files", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    if args.scholar_files:
        print("\n".join(f"cic/texts/{name}" for name, _, _ in scholar_stretches(root)))
        return 0
    hits = check(root)
    for hit in hits:
        print(hit)
    cards = len(load_cards(root))
    print(f"{len(hits)} card containment hit(s); {cards} stored card(s) checked")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
