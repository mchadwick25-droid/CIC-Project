"""Passages as a reader sees them: the passage, its heading, and the text on either side, read from the passage index."""
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path

CONTEXT_WORDS = 150
_TOKEN = re.compile(r"[a-z0-9]+")


@dataclass(frozen=True)
class Passage:
    id: int
    passage_id: str
    file: str
    division_locus: str
    division_title: str
    language: str
    byte_start: int
    byte_end: int
    text: str


def tokens(text: str) -> list[str]:
    return _TOKEN.findall(text.casefold().replace("’", "'").replace("'", ""))


def holds(text: str, quote: str) -> bool:
    """True when the quote's words appear in the text as one unbroken run, ignoring case, punctuation and spacing."""
    q, t = tokens(quote), tokens(text)
    if not q:
        return False
    first = q[0]
    for start in (i for i, w in enumerate(t) if w == first):
        if t[start:start + len(q)] == q:
            return True
    return False


_COLUMNS = "id, passage_id, file, division_locus, division_title, language, byte_start, byte_end, text"


def _row(row) -> Passage:
    return Passage(*row)


def get(db: Path, key: int | str) -> Passage | None:
    column = "id" if isinstance(key, int) else "passage_id"
    connection = sqlite3.connect(db)
    try:
        row = connection.execute(f"SELECT {_COLUMNS} FROM passages WHERE {column} = ?", (key,)).fetchone()
    finally:
        connection.close()
    return _row(row) if row else None


def neighbours(db: Path, passage: Passage) -> tuple[Passage | None, Passage | None]:
    """The passages just before and just after, in the same file and language, apparatus left out."""
    connection = sqlite3.connect(db)
    try:
        base = f"SELECT {_COLUMNS} FROM passages WHERE file = ? AND language = ? AND apparatus = 0 AND "
        before = connection.execute(base + "byte_start < ? ORDER BY byte_start DESC LIMIT 1",
                                    (passage.file, passage.language, passage.byte_start)).fetchone()
        after = connection.execute(base + "byte_start > ? ORDER BY byte_start ASC LIMIT 1",
                                   (passage.file, passage.language, passage.byte_start)).fetchone()
    finally:
        connection.close()
    return (_row(before) if before else None, _row(after) if after else None)


def setting_of(db: Path, passage: Passage, words: int = CONTEXT_WORDS) -> dict:
    """What a reader is shown: the heading, the passage whole, and up to `words` words on either side."""
    before, after = neighbours(db, passage)
    return {
        "section_heading": passage.division_title,
        "text_before": " ".join(before.text.split()[-words:]) if before else "",
        "passage": passage.text,
        "text_after": " ".join(after.text.split()[:words]) if after else "",
    }


def find(db: Path, file: str, quote: str) -> Passage | None:
    """The English passage of the file that holds the quote's opening words, or None."""
    opening = " ".join(tokens(quote)[:10])
    if not opening:
        return None
    connection = sqlite3.connect(db)
    try:
        rows = connection.execute(f"SELECT {_COLUMNS} FROM passages WHERE file = ? AND language = 'eng' AND apparatus = 0 "
                                  "ORDER BY byte_start", (file,)).fetchall()
    finally:
        connection.close()
    for row in rows:
        if holds(row[-1], opening):
            return _row(row)
    return None
