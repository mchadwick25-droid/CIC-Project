"""One question, asked of every passage in the Library in several ways and in the languages of the sources.

Each way returns passage numbers, best first. `every_way` returns them separately and together, so their worth can be compared.
"""
import re
import sqlite3
from pathlib import Path

from . import cards as catalogue
from .ingest import clean
from .search import rrf
from .store import STOP, TEXTS, ref

COMMON = 120_000  # a word in more passages than this does not help to tell them apart


class Library:
    def __init__(self, db: Path, cards: Path | None = None, meaning: Path | None = None):
        self.db, self.cards, self.con = db, cards, sqlite3.connect(db)
        self.con.execute("CREATE VIRTUAL TABLE IF NOT EXISTS temp.seen USING fts5vocab(main, fts, row)")
        self.freq: dict[str, int] = {}
        if meaning:
            from .meaning import Meaning
            self.meaning = Meaning(meaning)
        else:
            self.meaning = None

    def rare(self, w: str) -> bool:
        if w not in self.freq:
            r = self.con.execute("SELECT doc FROM temp.seen WHERE term=?", (fold(w),)).fetchone()
            self.freq[w] = r[0] if r else 0
        return self.freq[w] < COMMON

    def words(self, text: str, k: int, endings: bool = False) -> list[int]:
        got = [w for w in dict.fromkeys(re.findall(r"\w+", text.lower())) if w not in STOP and len(w) > 1 and self.rare(w)]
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
            texts = [question, i["standalone"], i["passage"], *(" ".join(q) for q in i.get("languages", {}).values())]
            lists = self.meaning.search(texts, k)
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


def fold(w: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c))
