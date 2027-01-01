"""One question, asked of every passage in the Library in several ways and in the languages of the sources.

Each way returns passage numbers, best first. `every_way` returns them separately and together, so their worth can be compared.
"""
import json
import re
import sqlite3
import unicodedata
from pathlib import Path

from . import cards as catalogue
from .ingest import clean
from .search import rrf
from .store import STOP, TEXTS, ref

COMMON = 120_000  # a word in more passages than this does not help to tell them apart


class Library:
    def __init__(self, db: Path, cards: Path | None = None, meaning: Path | None = None):
        self.db, self.cards, self.con = db, cards, sqlite3.connect(db)
        kept = db.with_suffix(".common.json")
        if not kept.exists():
            self.con.execute("CREATE VIRTUAL TABLE temp.seen USING fts5vocab(main, fts, row)")
            kept.write_text(json.dumps([r[0] for r in self.con.execute("SELECT term FROM temp.seen WHERE doc>=?", (COMMON,))]))
        self.common = set(json.loads(kept.read_text()))
        if meaning:
            from .meaning import Meaning
            self.meaning = Meaning(meaning)
        else:
            self.meaning = None
        self.meant = {}

    def prepare(self, jobs: list[tuple[str, dict]], k: int = 100) -> None:
        """Ask the meaning index about many questions in one pass; `every_way` then uses the answers."""
        texts = list(dict.fromkeys(t for q, i in jobs for t in sayings(q, i)))
        if self.meaning and texts:
            self.meant.update(zip(texts, self.meaning.search(texts, k)))

    def words(self, text: str, k: int, endings: bool = False) -> list[int]:
        got = [w for w in dict.fromkeys(re.findall(r"\w+", text.lower())) if w not in STOP and len(w) > 1 and fold(w) not in self.common]
        terms = [f'"{w[:-2]}"*' if endings and len(w) > 7 else f'"{w}"' for w in got]
        if not terms:
            return []
        return [r[0] for r in self.con.execute("SELECT rowid FROM fts WHERE fts MATCH ? ORDER BY bm25(fts,1.0,0.3) LIMIT ?", (" OR ".join(terms), k))]

    def number(self, address: str) -> int:
        stem, span = address.rsplit(":", 1)
        return self.con.execute("SELECT pid FROM passages WHERE start=? AND fid=(SELECT fid FROM files WHERE name IN (?,?))",
                                (int(span.split("-")[0]), stem + ".txt", stem + ".xml")).fetchone()[0]

    def every_way(self, question: str, i: dict, k: int = 100) -> dict[str, list[int]]:
        english = [question, i["standalone"], *i["phrasings"]]
        eng = rrf([self.words(t, k) for t in [*english, i["passage"]]])
        tongues = {c: rrf([self.words(t, k) for t in q]) for c, q in i.get("languages", {}).items()}
        loose = {c: rrf([self.words(t, k, True) for t in q]) for c, q in i.get("languages", {}).items()}
        out = {"the question as asked": self.words(question, k), "restated in English": eng,
               "and in other languages": rrf([eng, *tongues.values()], k=10), "and with word endings": rrf([eng, *(rrf([tongues[c], loose[c]]) for c in tongues)], k=10)}
        together = [eng, *(rrf([tongues[c], loose[c]]) for c in tongues)]
        if self.meaning:
            if any(t not in self.meant for t in sayings(question, i)):
                self.prepare([(question, i)], k)
            lists = [self.meant[t] for t in sayings(question, i)]
            out["by meaning alone"] = rrf(lists)
            out["words and meaning"] = rrf([*together, rrf(lists[:3]), rrf(lists[3:])] if lists[3:] else [*together, rrf(lists)], k=10)
            together += [rrf(lists[:3])] + ([rrf(lists[3:])] if lists[3:] else [])
        if self.cards:
            cat = [rrf([[self.number(x) for x in catalogue.described(self.cards, t, k)] for t in english]),
                   [self.number(x) for x in catalogue.inside(self.cards, self.db, i["standalone"], " ".join(english))]]
            out["with the catalogue"] = rrf([*together, *cat], k=10)
        return out

    def show(self, pid: int) -> dict:
        name, fmt, title, a, b, path = self.con.execute("""SELECT f.name,f.format,f.title,p.start,p."end",p.path FROM passages p JOIN files f USING(fid)
            WHERE p.pid=?""", (pid,)).fetchone()
        raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
        return {"ref": ref(Path(name).stem, a, b), "title": title, "section": path, "text": clean(raw[a:b], fmt != "plain")}


def sayings(question: str, i: dict) -> list[str]:
    return [question, i["standalone"], i["passage"], *(" ".join(q) for q in i.get("languages", {}).values())]


def fold(w: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c))
