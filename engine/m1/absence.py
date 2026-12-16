"""A gap in the Library is never voiced as the tradition's own absence.

Two kinds of absence look alike in a voiced sentence. A work the tradition
lost, or never had, may be voiced in the tradition's own terms ("has not come
down to you"). A work our Library lacks is a fact about the Library, never
the tradition's own word ("we do not hold it"). When the corpus map lists the
work with a vendored file, the sentence is false as well.

This module finds first-person absence sentences and tests the work they name
against the world's corpus map (cic/corpus-map/<census id>.yaml), whose rows
name a vendored file in cic/texts/. It also tests a source record marked
`kind: unvendored` against the same rows. Both tests read the map; nothing
here keeps a list of works.

A sentence or title "names" a row when it shares distinctive words with the
row's work title: a four-digit year, or a word of at least five letters that
no more than a few of the world's rows carry. The test is built to miss
before it accuses; a miss is closed by the record sweep, not by the gate.
"""
import re
import unicodedata
from functools import lru_cache
from pathlib import Path

import yaml

from . import horizon

REPO_ROOT = Path(__file__).resolve().parents[2]
MAP_DIR = REPO_ROOT / "cic" / "corpus-map"
TEXTS_DIR = REPO_ROOT / "cic" / "texts"

# A first-person statement that the tradition holds nothing of a work.
# "We hold X as a doctrine" is belief, not possession, and is not matched.
ABSENCE = re.compile(horizon.definition()["absence"]["first_person"], re.IGNORECASE)

_SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[\"'(\[]?[A-Z0-9])|\n\s*\n|\n\s*-\s")
_STOP = frozenset((
    "about above after again against along among another because before being below between could does doing during "
    "every first from further have having here hold into itself just might more most much must never nothing only "
    "other ours ourselves over same should since some such than that their theirs them then there these they this "
    "those through under until very were what when where which while whose will with within without would your "
    "yours text texts work works book books letter letters writing writings record records account accounts "
    "treatise volume source sources church churches world century years year word words name names whole part "
    "parts first second third full also hand hands come comes came down known name named says said tell told "
    "from copy copies edition editions latin greek english german french modern original reports report"
).split())
_MAX_DF = 4  # a word carried by more rows than this names no single work


def norm(text: str) -> str:
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()


def _stem(token: str) -> str:
    return token[:6]


def stems(text: str) -> set[str]:
    """Every distinctive-word candidate of a text, for a work title: a
    four-digit year, or the first six letters of a word of five or more
    letters (so Confutation and Confutatio meet)."""
    out = set()
    for token in re.findall(r"[a-z]{5,}|\b1\d{3}\b", norm(text)):
        if token.isdigit():
            out.add(token)
        elif token not in _STOP:
            out.add(_stem(token))
    return out


def names_in(text: str) -> set[str]:
    """What a sentence names: a four-digit year or a capitalized word that
    does not open a sentence (a title, a place, a person). Ordinary words
    name no work and are not looked at."""
    out = set()
    for sentence in sentences(text):
        for match in re.finditer(r"\b1\d{3}\b|(?<=[^.!?\"'(\[]\s)[A-Z][\w\u00c0-\u024f]{3,}", sentence):
            token = norm(match.group())
            if token.isdigit():
                out.add(token)
            elif token not in _STOP:
                out.add(_stem(token))
    return out


def sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENTENCE.split(text or "") if s.strip()]


def absence_statements(text: str) -> list[tuple[str, str]]:
    """Each first-person absence sentence of a text with its context, the
    sentence before it and itself (the work an absence names is often in
    the sentence before). Whitespace is folded."""
    parts = [" ".join(s.split()) for s in sentences(text)]
    return [(s, f"{parts[i - 1]} {s}" if i else s) for i, s in enumerate(parts) if ABSENCE.search(s)]


def absence_sentences(text: str) -> list[str]:
    return [s for s, _ in absence_statements(text)]


@lru_cache(maxsize=None)
def map_rows(census_id: str) -> tuple[dict, ...]:
    """The rows of a world's corpus map that name a vendored file. A row whose
    file is not in cic/texts/ is not a vendored work and is left out."""
    path = MAP_DIR / f"{census_id}.yaml"
    if not path.is_file():
        return ()
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    rows = []
    for row in doc.get("works") or []:
        if not isinstance(row, dict) or not row.get("source_file"):
            continue
        if not (TEXTS_DIR / row["source_file"]).is_file():
            continue
        rows.append(row)
    return tuple(rows)


def _row_words(row: dict) -> set[str]:
    return stems(str(row.get("work") or ""))


@lru_cache(maxsize=None)
def _document_frequency(census_id: str) -> dict[str, int]:
    df: dict[str, int] = {}
    for row in map_rows(census_id):
        for word in _row_words(row):
            df[word] = df.get(word, 0) + 1
    return df


def named_rows(census_id: str, text: str, *, need: int = 1) -> list[tuple[dict, list[str]]]:
    """Rows of the world's map whose work title shares distinctive words
    with `text`: each as (row, shared words). `need` is the least number of
    shared words; a shared year counts as two."""
    df = _document_frequency(census_id)
    words = {w for w in names_in(text) if 0 < df.get(w, 0) <= _MAX_DF}
    hits = []
    for row in map_rows(census_id):
        shared = sorted(words & _row_words(row))
        weight = sum(2 if w.isdigit() else 1 for w in shared)
        if shared and weight >= need:
            hits.append((row, shared))
    return hits


def census_id_for(records: dict, registry: dict) -> str | None:
    world_id = next((r.get("world_id") for r in records.values() if r.get("world_id")), None)
    entry = next((e for e in registry.values() if e.get("world_id") == world_id), None)
    return (entry or {}).get("census_id") or world_id


_GENERIC = frozenset("again epist letter works catech homili sermon histor commen treat transl volume ancien greek latin engli edition select princi".split())
# A source record for modern in-copyright scholarship or a modern translation
# is a different work from any older edition the map lists under the same name.
_MODERN_RIGHTS = re.compile(r"in-copyright modern", re.IGNORECASE)
_MODERN_EDITION = re.compile(r"in[- ]copyright|copyrighted|modern scholarship", re.IGNORECASE)


def _author_words(census_id: str) -> set[str]:
    """Word stems of the map's author names: a title that shares only a
    person's name with a row names that person's subject, not the work."""
    words = set()
    for row in map_rows(census_id):
        words |= {_stem(w) for w in re.findall(r"[a-z]{4,}", norm(str(row.get("author") or "").replace("-", " ")))}
    return words


def unvendored_matches(census_id: str, source: dict) -> list[tuple[dict, list[str]]]:
    """Rows of the world's map whose title carries the title words of a
    source record marked unvendored: at least two, and at least half of the
    record's own, once its author's name, the map's author names and generic
    words are set aside. A record for modern in-copyright scholarship is
    left alone."""
    if _MODERN_RIGHTS.search(str(source.get("rights_status") or "")) or _MODERN_EDITION.search(str(source.get("edition") or "")):
        return []
    skip = stems(str(source.get("author") or "")) | _GENERIC | _author_words(census_id)
    words = stems(str(source.get("work") or "")) - skip
    hits = []
    for row in map_rows(census_id):
        shared = sorted(words & (_row_words(row) - skip))
        if len(shared) >= 2 and len(shared) >= 0.5 * len(words):
            hits.append((row, shared))
    df = _document_frequency(census_id)
    return sorted(hits, key=lambda h: -sum(1 / max(1, df.get(w, 1)) for w in h[1]))


# "No text we hold names Zwingli": a claim about what the texts say, which the
# vendored texts can answer directly.
_NAMES = re.compile(r"\b(?:names|mentions|names\s+or\s+mentions)\s+((?:[A-Z][\w\u00c0-\u024f]+)(?:(?:,|\s+or|\s+and)\s+(?:(?:the\s+)?(?:\w+\s+at\s+)?)?[A-Z][\w\u00c0-\u024f]+)*)")


def names_claimed_absent(sentence: str) -> list[str]:
    """The names a first-person absence sentence says no text carries."""
    out = []
    for match in _NAMES.finditer(sentence):
        out += re.findall(r"[A-Z][\w\u00c0-\u024f]{3,}", match.group(1))
    return list(dict.fromkeys(out))


@lru_cache(maxsize=None)
def _file_has(path: str, name: str) -> bool:
    pattern = re.compile(r"\b" + re.escape(name) + r"\b")
    with open(path, encoding="utf-8", errors="ignore") as handle:
        return any(pattern.search(line) for line in handle)


def file_naming(census_id: str, name: str) -> str | None:
    """The first vendored file of the world's map whose text carries `name`."""
    for row in map_rows(census_id):
        if _file_has(str(TEXTS_DIR / row["source_file"]), name):
            return row["source_file"]
    return None
