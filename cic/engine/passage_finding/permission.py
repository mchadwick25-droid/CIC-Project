"""Whether a Representative may use a passage that a researcher has found and a blind reader has checked.

Finding and assessing never depend on this module. It answers only the last question, and a "no" keeps the passage as
evidence with the reasons. An outside book opens by the same ruling the records gate uses (`voicing-pair`, engine/m9).
"""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from .paths import RECORDS_DIR

OWN_WORDS, QUOTED = "own words", "quoted"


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


def held_for(testimony: str, speaker: str, years: dict, row: dict, rules: Rules) -> list[str]:
    """Every reason a Representative may not use the passage; empty when it may."""
    from engine.m9.confinement import exchange_problem

    why = []
    if testimony not in (OWN_WORDS, QUOTED):
        why.append("the words are not the tradition's own testimony")
    if not years:
        why.append("the testimony is undated")
    elif years["from"] < rules.window["start"] or years["to"] > rules.window["end"]:
        why.append(f"years {years['from']}-{years['to']} fall outside the world's window {rules.window['start']}-{rules.window['end']}")
    if speaker.casefold() in {name.casefold() for name in rules.outsiders}:
        why.append(f"{speaker} is an outsider to this world")
    if row.get("role") != "tradition":
        if testimony == OWN_WORDS:
            why.append("an outside author speaks for himself")
        problem = exchange_problem(row, rules.census_id, rules.pairs)
        if problem:
            why.append("the outside book" + problem)
        if speaker.casefold() not in {name.casefold() for name in rules.figures}:
            why.append(f"{speaker or 'the speaker'} is not one of the world's own people")
    return why
