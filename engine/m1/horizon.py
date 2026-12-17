"""Speaking only from inside the years: find, in text a world's voice
reads or writes, anything said from after the world's window closes.

Dated mentions (post_window_mentions):
- a gazetteer event (engine/m1/data/gazetteer.yaml) or a fleet modern_term
  display term whose year falls after the window's end;
- an explicit year after the window's end, written with an era marker or a
  preposition ("in 641", "AD 641", "641 CE");
- a century that begins after the window's end ("the fifth century" in a
  world that closes in 400).

The wider definition (horizon_breaches) adds the families in
engine/m1/data/horizon_definition.yaml: relative-time narration ("came
later", "later councils"), present-day framing ("today", "modern"), modern
church bodies and modern scholars after the window, project language, and
record-talk: a Representative speaking of its own evidence as a modern
archivist would ("our record", "what survives"). Record-talk binds the
Representative only; the Facilitator, speaking from outside every
tradition, is checked with speaker="facilitator".
A dated name the visitor brought may be echoed as theirs ("what you call
the Old Testament"); everything else is a breach wherever it stands.

The M1 horizon gate reads horizon_breaches on records; the reply check
(engine.m4.output_check) reads the same function on replies.
"""
import re
from functools import lru_cache
from pathlib import Path

import yaml

GAZETTEER_PATH = Path(__file__).resolve().parent / "data" / "gazetteer.yaml"
DEFINITION_PATH = Path(__file__).resolve().parent / "data" / "horizon_definition.yaml"
_LATEST_YEAR = 2100
_ORDINALS = {
    "first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
    "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12, "thirteenth": 13, "fourteenth": 14,
    "fifteenth": 15, "sixteenth": 16, "seventeenth": 17, "eighteenth": 18, "nineteenth": 19, "twentieth": 20,
}
# A number counting something ("about 500 monks") is not a year.
_COUNTED = (
    r"(?!\s*(?:BC|B\.C\.|BCE|B\.C\.E\.|years|copies|people|men|women|miles|monks|nuns|bishops|brothers|sisters"
    r"|letters|pages|lines|verses|times|days|soldiers|martyrs|households|families|villages|churches)\b)"
)
# A range in parentheses names a span of years ("(411-435)"), unless a
# reference stands before it ("Psalms (119-120)", "lines (1954-1958)").
_REFERENCE_BEFORE = re.compile(r"(?:psalms?|lines?|pp?\.|pages?|chapters?|ch\.|sections?|sec\.|verses?|nos?\.)\s*$", re.IGNORECASE)
_ERA_YEAR = re.compile(
    r"\b(?:AD|A\.D\.)\s*(\d{3,4})\b|\b(\d{3,4})\s*(?:AD|A\.D\.|CE|C\.E\.)\b"
    rf"|\b(?:in|by|after|until|from|around|about|circa|c\.)\s+(\d{{3,4}})\b{_COUNTED}"
    r"|\bin\s+the\s+(\d{2,3}0)s\b"
    r"|\((?P<range>\s*(\d{3,4})\s*[-\u2013]\s*\d{2,4}\s*)\)"
    rf"|\b(?:about|around|c\.|circa)\s+(\d{{3,4}})\s*[-\u2013]\s*\d{{2,4}}\b{_COUNTED}",
    re.IGNORECASE,
)
_GROUP_NAMES = [next((n for n, i in _ERA_YEAR.groupindex.items() if i == k), None) for k in range(1, _ERA_YEAR.groups + 1)]
_CENTURY = re.compile(r"\b(" + "|".join(_ORDINALS) + r"|\d{1,2}(?:st|nd|rd|th))[- ]century\b(?!\s*(?:BC|B\.C\.|BCE))", re.IGNORECASE)


@lru_cache(maxsize=1)
def gazetteer() -> tuple[tuple[str, int, re.Pattern], ...]:
    entries = yaml.safe_load(GAZETTEER_PATH.read_text()) or []
    return tuple(
        (e["label"], int(e["year"]), re.compile(r"\b(?:" + "|".join(re.escape(p) for p in e["patterns"]) + r")\b"))
        for e in entries
    )


def dated_terms(fleet: dict) -> list[tuple[str, int, re.Pattern]]:
    """The fleet modern_term records as (label, origin year, pattern)."""
    out = []
    for record in sorted(fleet.values(), key=lambda r: r["id"]):
        if record.get("record_type") == "modern_term" and record.get("origin_year") and record.get("display_terms"):
            pattern = re.compile(r"\b(?:" + "|".join(re.escape(t) for t in record["display_terms"]) + r")\b")
            out.append((f"the modern term '{record['display_terms'][0]}'", int(record["origin_year"]), pattern))
    return out


def _century_number(token: str) -> int:
    return _ORDINALS.get(token.lower()) or int(re.match(r"\d+", token).group())


def post_window_mentions(text: str, window_end: int, terms: list[tuple[str, int, re.Pattern]] = ()) -> list[str]:
    """Each mention in `text` of something after `window_end`, as a short
    description; empty when the text stays inside the window."""
    found = []
    for label, year, pattern in (*gazetteer(), *terms):
        if year > window_end and pattern.search(text):
            found.append(f"{label} ({year})")
    for match in _ERA_YEAR.finditer(text):
        if match.group("range") and _REFERENCE_BEFORE.search(text[: match.start()]):
            continue
        year = int(next(g for name, g in zip(_GROUP_NAMES, match.groups()) if g and name != "range"))
        if window_end < year <= _LATEST_YEAR:
            found.append(f"the year {year}")
    for match in _CENTURY.finditer(text):
        century = _century_number(match.group(1))
        if (century - 1) * 100 + 1 > window_end:
            found.append(f"the {match.group(0).lower()}")
    return list(dict.fromkeys(found))


FAMILIES = ("gazetteer", "modern_term", "year", "century", "relative_time", "present_day",
            "modern_church", "modern_scholar", "project_language", "record_talk")
# The Facilitator speaks from outside every tradition: it may name a modern
# scholar (a premise correction gives one scholar's view as that scholar's),
# and it may speak of "the surviving evidence", which in a Representative's
# mouth is record-talk.
SPEAKERS = ("representative", "facilitator")
_FACILITATOR_MAY = frozenset({"modern_scholar", "record_talk"})
# Families a visitor's own later word may be echoed under.
ECHOABLE = frozenset({"gazetteer", "modern_term", "modern_church"})


@lru_cache(maxsize=1)
def definition() -> dict:
    return yaml.safe_load(DEFINITION_PATH.read_text())


def _whole_words(patterns: list[str]) -> re.Pattern:
    return re.compile(r"\b(?:" + "|".join(re.escape(p) for p in patterns) + r")\b")


@lru_cache(maxsize=1)
def _compiled() -> dict:
    d = definition()
    flags = re.IGNORECASE
    scholar = d["modern_scholar"]
    return {
        "relative_time": [(e["label"], re.compile(e["pattern"], flags)) for e in d["relative_time"]],
        "present_day": [(e["label"], re.compile(e["pattern"], flags)) for e in d["present_day"]],
        "modern_church": [(e["label"], int(e["year"]), _whole_words(e["patterns"])) for e in d["modern_church"]],
        "modern_scholar": [(e["label"], int(scholar["generic_year"]), re.compile(e["pattern"], flags)) for e in scholar["generic"]]
        + [(e["label"], int(e["year"]), _whole_words(e["patterns"])) for e in scholar["named"]],
        "project_language": [(e["label"], re.compile(e["pattern"], 0 if e["label"] == "the machine" else flags)) for e in d["project_language"]],
        "record_talk": [(e["label"], re.compile(e["pattern"], flags)) for e in d["record_talk"]],
        "echo_before": re.compile(d["echo"]["before"] + r"[^.?!;]{0,40}$", flags),
        "echo_after": re.compile(d["echo"]["after"], flags),
        "echo_never": re.compile(d["echo"]["never_after"], flags),
    }


def _is_echo(text: str, start: int, end: int) -> bool:
    """The name at text[start:end] is named as the visitor's own word."""
    c = _compiled()
    before = text[max(0, start - 60): start]
    frame = c["echo_before"].search(before)
    if frame and not c["echo_never"].search(before[frame.start():]):
        return True
    return bool(c["echo_after"].search(text[end: end + 40]))


def horizon_breaches(
    text: str, window_end: int | None, terms: list[tuple[str, int, re.Pattern]] = (), *, speaker: str = "representative",
) -> list[dict]:
    """Every place `text` speaks from outside the world's own time, as
    {"family", "label", "match"}; empty when it stays inside. Project
    language and present-day framing count in every world; dated names
    count only after `window_end` (None checks the undated families only).
    A Facilitator text may name a modern scholar and may speak of the
    evidence; record-talk counts only for the Representative."""
    if speaker not in SPEAKERS:
        raise ValueError(f"unknown speaker {speaker!r}; expected one of {SPEAKERS}")
    found: list[dict] = []

    def add(family: str, label: str, match: str) -> None:
        found.append({"family": family, "label": label, "match": match})

    def dated(family: str, label: str, year: int, pattern: re.Pattern) -> None:
        if window_end is None or year <= window_end:
            return
        for m in pattern.finditer(text):
            if family in ECHOABLE and _is_echo(text, m.start(), m.end()):
                continue
            add(family, f"{label} ({year})", m.group(0))
            return

    for label, year, pattern in gazetteer():
        dated("gazetteer", label, year, pattern)
    for label, year, pattern in terms:
        dated("modern_term", label, year, pattern)
    if window_end is not None:
        for mention in post_window_mentions(text, window_end):
            if mention.startswith("the year "):
                add("year", mention, mention.removeprefix("the year "))
            elif mention.startswith("the ") and "century" in mention:
                add("century", mention, mention.removeprefix("the "))
    c = _compiled()
    undated = ("relative_time", "present_day", "project_language", "record_talk")
    for family in undated:
        for label, pattern in c[family]:
            if m := pattern.search(text):
                add(family, label, m.group(0))
    for family in ("modern_church", "modern_scholar"):
        for label, year, pattern in c[family]:
            dated(family, label, year, pattern)
    if speaker == "facilitator":
        found = [b for b in found if b["family"] not in _FACILITATOR_MAY]
    return found
