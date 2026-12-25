"""Follow the release's relationships from a claim to the books and statements that bear on it. No model, no word search."""
from __future__ import annotations

import functools
import math
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import words

NEAR = 60          # lines: how close two citations must stand to bear on one passage
OWN, EDITION, PASSAGE, WORK, AUTHOR = ("same volume", "may hold the same work", "cited with this passage",
                                       "cited by records on this work", "same author")
WEIGHT = {OWN: 5.0, EDITION: 4.0, PASSAGE: 3.0, WORK: 2.0, AUTHOR: 0.5}


def keys(text: str) -> set[str]:
    return {w[:7] for w in words.fold(text).split() if len(w) > 3}


class Links:
    def __init__(self, release: Path) -> None:
        self.db = sqlite3.connect(f"file:{release}?mode=ro", uri=True)
        self.file = dict(self.db.execute("SELECT edition_id, file FROM edition"))
        self.edition = {f: e for e, f in self.file.items()}

    def all(self, sql: str, *args) -> list[tuple]:
        return self.db.execute(sql, args).fetchall()

    @functools.cached_property
    def said(self) -> dict[str, tuple[set[str], str, str]]:
        """Every statement: its words as keys, its own text, and whose word it is."""
        out = {t: (keys(f"{s} {about}"), s, voice) for t, s, voice, about in self.all(
            "SELECT s.thing_id, s.words, s.voice, t.label FROM statement s JOIN thing t ON t.thing_id = s.about_id "
            "JOIN thing own ON own.thing_id = s.thing_id WHERE own.kind <> 'gap'")}
        out |= {t: (keys(label), label, "our description") for t, label in self.all(
            "SELECT thing_id, label FROM thing WHERE kind IN ('tradition_link', 'world_record')")}
        return out

    @functools.cached_property
    def rarity(self) -> dict[str, float]:
        seen = Counter(w for k, _, _ in self.said.values() for w in k)
        return {w: math.log(len(self.said) / n) for w, n in seen.items()}

    @functools.cached_property
    def cited(self) -> dict[str, list[tuple[str, int, int]]]:
        out = defaultdict(list)
        for thing, edition, first, last in self.all("SELECT thing_id, edition_id, first_line, last_line FROM citation"):
            out[thing].append((edition, first, last))
        return out

    def books(self, file: str, lines: list[tuple[str, int]], rows: list[str], hide: str = "") -> dict[str, tuple[float, str]]:
        """Books that bear on a claim, by edition: a weight and the plainest reason. `hide` leaves one work's own record out."""
        found: dict[str, Counter] = defaultdict(Counter)
        found[self.edition[file]][OWN] = 1
        mine = [f"MR:{r}" for r in rows]
        marks = ",".join("?" * len(mine)) or "''"
        same = {b if a in mine else a for a, b in self.all(
            f"SELECT from_id, to_id FROM relation WHERE type = 'may be the same work as' AND (from_id IN ({marks}) OR to_id IN ({marks}))",
            *mine, *mine)}
        for row in same:
            for (edition,) in self.all("SELECT to_id FROM relation WHERE from_id = ? AND type = 'in edition'", row):
                found[edition][EDITION] = 1
        for (edition,) in self.all(
                f"SELECT DISTINCT i.to_id FROM relation w JOIN relation o ON o.to_id = w.to_id AND o.type = 'written by' "
                f"JOIN relation i ON i.from_id = o.from_id AND i.type = 'in edition' WHERE w.type = 'written by' AND w.from_id IN ({marks})", *mine):
            found[edition][AUTHOR] = 1
        for name, line in lines:
            for (thing,) in self.all("SELECT DISTINCT thing_id FROM citation WHERE edition_id = ? AND first_line <= ? AND last_line >= ?",
                                     self.edition[name], line + NEAR, line - NEAR):
                if not (hide and thing.startswith(hide + "/")):
                    for edition in {e for e, _, _ in self.cited[thing]}:
                        found[edition][PASSAGE] += 1
        kin = mine + sorted(same)
        marks = ",".join("?" * len(kin)) or "''"
        for (work,) in self.all(f"SELECT DISTINCT from_id FROM relation WHERE type = 'catalogued as' AND to_id IN ({marks})", *kin):
            if work != hide:
                for edition, n in self.all("SELECT edition_id, COUNT(*) FROM citation WHERE thing_id LIKE ? GROUP BY 1", work + "/%"):
                    found[edition][WORK] += n
        return {e: (sum(WEIGHT[r] * (1 + math.log(n)) for r, n in why.items()), max(why, key=WEIGHT.get)) for e, why in found.items()}

    def signposts(self, text: str, books: dict[str, tuple[float, str]], hide: str = "", top: int = 12) -> list[dict]:
        """Statements already made that share the claim's rarer words, those about its own books first."""
        mine = keys(text)
        ranked = []
        for thing, (held, said, voice) in self.said.items():
            if hide and thing.startswith(hide + "/") or not self.cited.get(thing):
                continue
            score = sum(self.rarity[w] for w in mine & held)
            if score:
                near = max((books[e][0] for e, _, _ in self.cited[thing] if e in books), default=0)
                ranked.append((score * (1 + 0.25 * math.log1p(near)), thing, said, voice))
        ranked.sort(key=lambda r: (-r[0], r[1]))
        return [{"thing": t, "says": s, "voice": v, "score": round(n, 1),
                 "places": [(self.file[e], a, b) for e, a, b in self.cited[t]]} for n, t, s, v in ranked[:top]]
