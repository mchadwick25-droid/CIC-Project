"""Whether a Representative may use a passage that a researcher has found and a blind reader has checked.

Finding and assessing never depend on this module. It answers only the last question, and a "no" keeps the passage as
evidence with the reasons. An outside book opens by the same ruling the records gate uses (`voicing-pair`, engine/m9).
"""
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from .paths import RECORDS_DIR

OWN_WORDS, QUOTED = "own words", "quoted"
TOLD = ("retold", "charge", "outside description")


@dataclass(frozen=True)
class Rules:
    window: dict
    census_id: str
    pairs: dict
    figures: frozenset | set
    outsiders: frozenset | set = frozenset()


def people(world: str, records_dir: Path = RECORDS_DIR) -> tuple[frozenset[str], frozenset[str]]:
    """The world's own people, and the outsiders and opponents it also keeps as figures."""
    from .proof import front_matter, speaker_name

    register = {speaker_name(p.stem): front_matter(p).get("register") for p in (records_dir / world / "figure").glob("*.md")}
    return (frozenset(n for n, r in register.items() if r == "emic"), frozenset(n for n, r in register.items() if r != "emic"))


@lru_cache
def rules_for(world: str) -> Rules:
    from engine.m1.registry import load_registry
    from engine.m9.loader import read_pairs
    from engine.m9.shelf import pair_rulings

    entry = load_registry()[world]
    return Rules(entry["time_window"], entry["census_id"], pair_rulings(read_pairs()[0]), *people(world))


def _name(text: str) -> frozenset[str]:
    plain = unicodedata.normalize("NFKD", text.casefold())
    return frozenset(re.findall(r"[a-z0-9]+", plain)) - {"of", "the", "st", "saint", "bishop", "and", "emperor", "pope"}


def _outsider(speaker: str, rules: Rules) -> bool:
    """The name is, or could be, that of someone the world keeps as an outsider."""
    named = _name(speaker)
    return any(named and (named <= other or other <= named) for other in map(_name, rules.outsiders) if other)


def _own(speaker: str, row: dict, rules: Rules) -> bool:
    """One of the world's own people, or the writer of the tradition's own book."""
    names = set(rules.figures) | ({str(row.get("author") or "").replace("-", " ")} if row.get("role") == "tradition" else set())
    return any(known and known <= _name(speaker) for known in map(_name, names))


def held_for(testimony: str, speaker: str, years: dict, row: dict, rules: Rules) -> list[str]:
    """Every reason a Representative may not use the passage; empty when it may. A tradition's own writer may charge,
    retell and describe in his own voice; an outside writer who does so gives an outside view."""
    from engine.m9.confinement import exchange_problem

    why, inside = [], row.get("role") == "tradition"
    if testimony not in (OWN_WORDS, QUOTED, *(TOLD if inside else ())):
        why.append("the words are not the tradition's own testimony")
    if not years:
        why.append("the testimony is undated")
    elif years["from"] < rules.window["start"] or years["to"] > rules.window["end"]:
        why.append(f"years {years['from']}-{years['to']} fall outside the world's window {rules.window['start']}-{rules.window['end']}")
    began = (row.get("date") or {}).get("start")
    if years and isinstance(began, int) and years["to"] < began:
        why.append("the date is earlier than the book and rests on the proposal alone")
    if _outsider(speaker, rules):
        why.append(f"{speaker} is, or may be, an outsider to this world")
    elif (testimony == QUOTED or not inside) and not _own(speaker, row, rules):
        why.append(f"{speaker or 'the speaker'} is not known as one of the world's own people")
    if not inside:
        if testimony == OWN_WORDS:
            why.append("an outside author speaks for himself")
        problem = exchange_problem(row, rules.census_id, rules.pairs)
        if problem:
            why.append("the outside book" + problem)
    return why
