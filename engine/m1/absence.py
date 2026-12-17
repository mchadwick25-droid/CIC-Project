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
row's work title: a year (four digits, or three inside the world's window),
or a word of at least five letters that no more than a few of the world's
rows carry. One word is enough when only one or two rows carry it and the
sentence writes it as a title (the Confutation, the Philocalia); a commoner word needs a second. A word is
read whole as well as by its stem, so Ecclesiastes is not lost among
Ecclesiastical. The test is built to miss before it accuses; a miss is
closed by the record sweep, not by the gate.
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
_RARE_DF = 2  # a word carried by no more rows than this names a work by itself
# Capitalized words that open a sentence without naming anything.
_OPENERS = frozenset(
    "many some even such still then thus yet their those these there though although whether perhaps today "
    "nothing nobody neither either".split()
)


def norm(text: str) -> str:
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()


def _stem(token: str) -> str:
    return token[:6]


def stems(text: str, whole: bool = False) -> set[str]:
    """Every distinctive-word candidate of a text, for a work title: a
    year (four digits, or three), or a word of five or more letters, given
    its first six letters, and whole when asked (so Confutation and Confutatio
    meet by their stem, and Ecclesiastes is not lost among Ecclesiastical)."""
    out = set()
    for token in re.findall(r"[a-z]{5,}|\b[1-9]\d{2,3}\b", norm(text)):
        if token.isdigit():
            out.add(token)
        elif token not in _STOP:
            out.add(_stem(token))
            if whole:
                out.add(token)
    return out


def names_in(text: str, window: tuple[int, int] | None = None) -> dict[str, set[str]]:
    """What a sentence names, each with the capitalized words beside it: a
    year (four digits, or three inside the window) or a capitalized word that
    is not a plain sentence opener. Ordinary lower-case words name no work and
    are not looked at. Each word comes whole and as its stem. A word written
    as a title ("the Confutation", "Rome's Confutation", "homilies on Ecclesiastes") carries the marker
    "*" in its set, so a rare word named that way is read as naming its work."""
    out: dict[str, set[str]] = {}
    for sentence in sentences(text):
        found = list(re.finditer(r"\b[1-9]\d{2,3}\b|[A-Z][\w\u00c0-\u024f]{3,}", sentence))
        for match in found:
            token = norm(match.group())
            if token.isdigit():
                if len(token) == 4 or (window and window[0] <= int(token) <= window[1]):
                    out.setdefault(token, set())
                continue
            if token in _STOP or token in _OPENERS:
                continue
            before = sentence[:match.start()]
            after = sentence[match.end():]
            beside = set()
            if re.search(r"\b[Tt]he\s+$|['\u2019]s\s+$|\b(?:homil\w+|sermons?|commentar\w+|treatises?|tracts?|letters?|epistles?|orations?|discourses?)\s+(?:on|of|to|against|for)\s+$", before):
                beside.add("*")
            for pattern, side in ((r"\b([A-Z][\w\u00c0-\u024f]{3,})(?:['\u2019]s)?\s+$", before),
                                  (r"^(?:['\u2019]s)?\s+([A-Z][\w\u00c0-\u024f]{3,})", after)):
                neighbour = re.search(pattern, side)
                if neighbour:
                    word = norm(neighbour.group(1))
                    beside |= {word, _stem(word)}
            for key in (_stem(token), token):
                out.setdefault(key, set()).update(beside)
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
    return stems(str(row.get("work") or ""), whole=True)


@lru_cache(maxsize=None)
def _document_frequency(census_id: str) -> dict[str, int]:
    df: dict[str, int] = {}
    for row in map_rows(census_id):
        for word in _row_words(row):
            df[word] = df.get(word, 0) + 1
    return df


def named_rows(census_id: str, text: str, *, need: int = 1, window: tuple[int, int] | None = None, own: str | None = None) -> list[tuple[dict, list[str]]]:
    """Rows of the world's map whose work title shares distinctive words
    with `text`: each as (row, shared words). `need` is the least weight of
    shared words: a shared year, or a word only one or two rows carry,
    weighs two; any other shared word weighs one. Of a word's whole form
    and its stem, the rarer is read. `own` is the absence sentence itself
    when `text` is that sentence with the one before it: a year or a rare
    word counts double only in the sentence itself."""
    df = _document_frequency(census_id)
    named = {w: beside for w, beside in names_in(text, window).items() if 0 < df.get(w, 0) <= _MAX_DF}
    in_own = set(names_in(own, window)) if own is not None else set(named)
    hits = []
    for row in map_rows(census_id):
        row_words = _row_words(row)
        shared = sorted(set(named) & row_words)
        weight = {w: 2 if w in in_own and (w.isdigit() or df[w] <= _RARE_DF and ("*" in named[w] or named[w] & row_words)) else 1
                  for w in shared}
        # a word and its own stem name one thing: count the heavier once
        counted = {}
        for w, wt in weight.items():
            key = w[:6] if not w.isdigit() else w
            counted[key] = max(counted.get(key, 0), wt)
        if shared and sum(counted.values()) >= need:
            hits.append((row, shared))
    return hits


def window_for(records: dict, registry: dict) -> tuple[int, int] | None:
    world_id = next((r.get("world_id") for r in records.values() if r.get("world_id")), None)
    entry = next((e for e in registry.values() if e.get("world_id") == world_id), None)
    win = (entry or {}).get("time_window") or {}
    try:
        return int(win["start"]), int(win["end"])
    except (KeyError, TypeError, ValueError):
        return None


def census_id_for(records: dict, registry: dict) -> str | None:
    world_id = next((r.get("world_id") for r in records.values() if r.get("world_id")), None)
    entry = next((e for e in registry.values() if e.get("world_id") == world_id), None)
    return (entry or {}).get("census_id") or world_id


_GENERIC = frozenset("again epist letter works catech homili sermon histor commen treat transl volume ancien greek latin engli edition select princi".split())
# A source record for modern in-copyright scholarship or a modern translation
# is a different work from any older edition the map lists under the same name.
# Only the first clause of the record's rights_status is read for this, up to
# its first semicolon, full stop or parenthesis: that clause is the record's
# claim about what it cites. The rest of the field, like the edition text, may
# discuss other editions (a modern translation of an ancient work whose
# original the Library holds) and is not read. The clause must claim copyright
# or modern scholarship outright: a clause that denies copyright or claims the public domain
# makes no such claim. Even that claim is not trusted alone: a record is
# credited with a modern, in-copyright edition only when its citation names no
# imprint of 1930 or earlier, the cut at which the vendored files' own rights
# lines read "pd-us-by-date" (a record that names a 1930 imprint and calls it
# in copyright is wrong, and the vendored file shows it).
_MODERN_RIGHTS = re.compile(r"in[- ]copyright|copyrighted|modern scholarship", re.IGNORECASE)
_NOT_MODERN = re.compile(r"\bnot\s+(?:an?\s+)?(?:in[- ]copyright|copyrighted|modern)|public[- ]domain", re.IGNORECASE)
_PD_BY_DATE_YEAR = 1930


def _person_words(name: str) -> set[str]:
    """Word stems of a person's or a body's name (an author field, a map
    author slug): words of three letters or more."""
    return {_stem(w) for w in re.findall(r"[a-z]{3,}", norm(str(name or "")).replace("_", " "))}


def _same_author(record_author: str, row_author: str) -> bool:
    """True when every word of the row's author slug begins a word of the
    record's author (basil and Basil of Caesarea, gregory_naz and Gregory of
    Nazianzus, not Gregory of Nyssa). A slug abbreviates; a record's name
    does not, so only the slug's word may be the shorter."""
    row_words = _person_words(row_author)
    record_words = _person_words(record_author)
    return bool(row_words) and all(any(b.startswith(a) for b in record_words) for a in row_words)


@lru_cache(maxsize=None)
def _person_names(census_id: str) -> frozenset[str]:
    """Word stems, five letters or more, of the names the map gives as
    authors (people, and some councils and collections). A title that shares
    only such a name with a row names that person's subject, not the row's
    work, so these names count only in the same-author rule of
    unvendored_matches (Basil's Against Eunomius)."""
    words = set()
    for row in map_rows(census_id):
        words |= {w for w in _person_words(str(row.get("author") or "")) if len(w) >= 5}
    return frozenset(words)


def _modern_edition(source: dict) -> bool:
    """True when the first clause of the record's own rights_status says
    that what it cites is modern, in-copyright scholarship or a modern
    translation, and its citation gives, in parentheses, no imprint that the
    vendored files' own public-domain-by-date line covers. (The rest of the
    rights_status and the edition text may discuss other editions and are
    not read.)"""
    head = re.split(r"[;.(]", str(source.get("rights_status") or ""), maxsplit=1)[0]
    if not _MODERN_RIGHTS.search(head) or _NOT_MODERN.search(head):
        return False
    imprints = re.findall(r"\([^()]*\)", str(source.get("citation") or ""))
    return not any(int(y) <= _PD_BY_DATE_YEAR for y in re.findall(r"\b1[0-9]{3}\b", " ".join(imprints)))


def unvendored_matches(census_id: str, source: dict) -> list[tuple[dict, list[str]]]:
    """Rows of the world's map whose title carries the title words of a
    source record marked unvendored. A work is its author and its title.
    The record's author's name, each row's own author's name and generic
    words are set aside from the titles. A row names the record's work in
    one of two ways. By the general rule, the two share at least two title
    words, the names of the map's authors set aside as well (a title that
    shares only a person's name with a row names that person's subject),
    and either at least half of the record's own or two names that only one
    or two rows of the map carry. By the same-author rule, the row is by the
    record's own author, and the record's whole title, its notes in
    parentheses aside, is one name of a person the map knows as an author,
    which the row's title carries and no more than one or two of that
    author's rows do: a work named for the person it answers or addresses
    (Basil's Against Eunomius). A record for a modern, in-copyright edition
    is left alone (see _modern_edition)."""
    if _modern_edition(source):
        return []
    author = str(source.get("author") or "")
    skip = stems(author) | _GENERIC
    work = str(source.get("work") or "")
    words = stems(work) - skip
    words_general = words - _person_names(census_id)
    title = stems(re.sub(r"\([^()]*\)", " ", work)) - skip  # the title without the record's notes on it
    named = stems(" ".join(re.findall(r"\b[A-Z][a-z]{4,}|\b1\d{3}\b", work))) - skip  # written as names: Julitta, Mamas, Eunomius, 1539
    df = _document_frequency(census_id)
    rows = map_rows(census_id)
    own_rows = [row for row in rows if _same_author(author, str(row.get("author") or ""))]
    people = _person_names(census_id) - _person_words(author)
    own_df: dict[str, int] = {}
    for row in own_rows:
        for word in _row_words(row):
            own_df[word] = own_df.get(word, 0) + 1
    hits = []
    for row in rows:
        shared = sorted(words & (_row_words(row) - skip - _person_words(str(row.get("author") or ""))))
        shared_general = [w for w in shared if w in words_general]
        rare = [w for w in shared_general if w in named and df.get(w, 0) <= _RARE_DF]
        general = len(shared_general) >= 2 and (len(shared_general) >= 0.5 * len(words_general) or len(rare) >= 2)
        own_name = (row in own_rows and len(title) == 1 and title <= set(shared)
                    and all(w in named and w in people and own_df.get(w, 0) <= _RARE_DF for w in title))
        if general or own_name:
            hits.append((row, shared))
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
