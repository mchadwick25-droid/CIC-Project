"""A passage index in the shape the search reads, written from Passage objects, for tests."""
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE passages (id INTEGER PRIMARY KEY, passage_id TEXT NOT NULL UNIQUE, file TEXT NOT NULL,
    division_locus TEXT NOT NULL, division_title TEXT NOT NULL, language TEXT NOT NULL, apparatus INTEGER NOT NULL,
    byte_start INTEGER NOT NULL, byte_end INTEGER NOT NULL, work_locus TEXT NOT NULL, text TEXT NOT NULL);
CREATE VIRTUAL TABLE passage_fts USING fts5(context, text, tokenize='unicode61 remove_diacritics 2');
"""


def write_db(path: Path, passages, version: str = "test-version") -> Path:
    path.unlink(missing_ok=True)
    connection = sqlite3.connect(path)
    try:
        connection.executescript(SCHEMA)
        connection.execute("INSERT INTO meta VALUES ('version', ?)", (version,))
        for number, p in enumerate(passages, 1):
            connection.execute("INSERT INTO passages VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                               (number, p.passage_id, p.file, p.division_locus, p.division_title, p.language,
                                int(p.apparatus), p.byte_start, p.byte_end, "", p.text))
            connection.execute("INSERT INTO passage_fts (rowid, context, text) VALUES (?, '', ?)", (number, p.text))
        connection.commit()
    finally:
        connection.close()
    return path
