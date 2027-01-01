"""The search index: one SQLite file with the source passages and, apart from them, each layer made from them.

Source text is in `passages`. What is made from it is kept in stores of its own, each stamped in `layers` with its producer,
the producer's revision, the date, and the sha256 of the source file it was made from:

  words         the keyword tables over the source text
  context       author, work and heading lines, and their keyword table
  translation   machine translations, search keys only, and their keyword table
  vectors:...   one store for each model and each layer it read

Any one layer can be dropped and made again without touching the others. A file is cut again only when its bytes, its segmenter
version or the index format changes; its layers go with it.
"""
import datetime
import hashlib
import re
import sqlite3
import time
from collections import Counter
from pathlib import Path
from typing import Iterable, Mapping, Sequence

import numpy as np

from . import catalog, normalize, paths, segments
from .catalog import Row
from .schemas import BuildReport

FORMAT = "4"
WINDOW_WORDS = 220
DENSE_WINDOW_WORDS = 130
DENSE_LANGUAGES = frozenset(("grc", "syr", "rus", "chu", "ara", "heb", "hye", "gez", "cop", "und"))
VECTOR_SOURCES = ("text", "context", "translation")

SCHEMA = """
CREATE TABLE IF NOT EXISTS files (
    id INTEGER PRIMARY KEY, file TEXT NOT NULL UNIQUE, sha256 TEXT NOT NULL, segmenter TEXT NOT NULL, format TEXT NOT NULL,
    rows_digest TEXT NOT NULL, passages INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS layers (
    file_id INTEGER NOT NULL REFERENCES files(id) ON DELETE CASCADE, layer TEXT NOT NULL, producer TEXT NOT NULL, revision TEXT NOT NULL,
    made TEXT NOT NULL, source_sha256 TEXT NOT NULL, PRIMARY KEY (file_id, layer)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS map_rows (
    id INTEGER PRIMARY KEY, file_id INTEGER NOT NULL REFERENCES files(id) ON DELETE CASCADE, entry TEXT NOT NULL,
    row_id TEXT NOT NULL, author TEXT NOT NULL, work TEXT NOT NULL, role TEXT NOT NULL, date TEXT NOT NULL,
    names_division INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS passages (
    id INTEGER PRIMARY KEY, file_id INTEGER NOT NULL REFERENCES files(id) ON DELETE CASCADE, passage_id TEXT NOT NULL UNIQUE,
    segment_id TEXT NOT NULL, words_hash TEXT NOT NULL, division TEXT NOT NULL, division_title TEXT NOT NULL, language TEXT NOT NULL, apparatus INTEGER NOT NULL,
    speaker TEXT NOT NULL, ocr_score REAL, byte_start INTEGER NOT NULL, byte_end INTEGER NOT NULL,
    line_start INTEGER NOT NULL, line_end INTEGER NOT NULL, text TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS bindings (
    passage INTEGER NOT NULL REFERENCES passages(id) ON DELETE CASCADE, map_row INTEGER NOT NULL REFERENCES map_rows(id) ON DELETE CASCADE,
    PRIMARY KEY (passage, map_row)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS context (passage INTEGER PRIMARY KEY REFERENCES passages(id) ON DELETE CASCADE, line TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS machine_translation (passage INTEGER PRIMARY KEY REFERENCES passages(id) ON DELETE CASCADE, english TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS vectors (
    file_id INTEGER NOT NULL REFERENCES files(id) ON DELETE CASCADE, layer TEXT NOT NULL, language TEXT NOT NULL,
    owners BLOB NOT NULL, data BLOB NOT NULL, dim INTEGER NOT NULL, PRIMARY KEY (file_id, layer, language));
CREATE INDEX IF NOT EXISTS vectors_layer ON vectors (layer, language, file_id);
CREATE INDEX IF NOT EXISTS passages_file ON passages (file_id, byte_start);
CREATE INDEX IF NOT EXISTS passages_words ON passages (words_hash);
CREATE INDEX IF NOT EXISTS bindings_row ON bindings (map_row);
CREATE INDEX IF NOT EXISTS map_rows_entry ON map_rows (entry);
CREATE INDEX IF NOT EXISTS map_rows_file ON map_rows (file_id);
CREATE VIRTUAL TABLE IF NOT EXISTS fts_english USING fts5(words, content='', contentless_delete=1, tokenize="porter unicode61 remove_diacritics 2");
CREATE VIRTUAL TABLE IF NOT EXISTS fts_folded USING fts5(words, content='', contentless_delete=1, tokenize="unicode61");
CREATE VIRTUAL TABLE IF NOT EXISTS fts_context USING fts5(words, content='', contentless_delete=1, tokenize="porter unicode61 remove_diacritics 2");
CREATE VIRTUAL TABLE IF NOT EXISTS fts_translation USING fts5(words, content='', contentless_delete=1, tokenize="porter unicode61 remove_diacritics 2");
"""

LAYER_TABLES = {"words": ("fts_english", "fts_folded"), "context": ("fts_context",), "translation": ("fts_translation",)}
_SPACES = re.compile(r"\s+")


def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path, timeout=120)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = WAL")
    connection.execute("PRAGMA synchronous = NORMAL")
    connection.executescript(SCHEMA)
    return connection


def code_revision(*modules: str) -> str:
    digest = hashlib.sha256()
    for name in modules:
        digest.update((paths.PACKAGE / name).read_bytes())
    return digest.hexdigest()[:16]


def line_numbers(data: bytes, offsets: Iterable[int]) -> dict[int, int]:
    breaks = np.flatnonzero(np.frombuffer(data, dtype=np.uint8) == 10)
    wanted = np.array(sorted(set(offsets)), dtype=np.int64)
    return dict(zip(wanted.tolist(), (np.searchsorted(breaks, wanted, side="left") + 1).tolist()))


def stable_ids(file: str, records: Sequence[Mapping]) -> list[str]:
    """`<file>#<division>#<hash of the passage's own words>`: the same after a source update that leaves the words alone.
    Passages of one division with the same words are told apart by a counter."""
    out, seen = [], Counter()
    for r in records:
        own = " ".join(normalize.words(normalize.fold(r["text"]))) or r["text"]
        name = f"{file}#{r['division_locus']}#{hashlib.sha256(own.encode('utf-8', 'surrogatepass')).hexdigest()[:12]}"
        seen[name] += 1
        out.append(name if seen[name] == 1 else f"{name}.{seen[name]}")
    return out


def context_line(bound: Sequence[Row], title: str, authors_in_file: int = 1) -> str:
    """Author, work and section heading, in the corpus map's and the edition's own words."""
    row = catalog.named(bound, authors_in_file)
    parts = [catalog.display_name(row.author), row.work, title] if row else [title]
    return ". ".join(_SPACES.sub(" ", p).strip()[:200] for p in parts if p and p.strip())


class Index:
    def __init__(self, path: Path):
        self.path = path
        self.db = connect(path)

    def close(self) -> None:
        self.db.close()

    def _stamp(self, file_id: int, layer: str, producer: str, revision: str) -> None:
        self.db.execute("INSERT OR REPLACE INTO layers SELECT id, ?, ?, ?, ?, sha256 FROM files WHERE id = ?",
                        (layer, producer, revision, datetime.date.today().isoformat(), file_id))

    def _passages(self, file_id: int) -> list[int]:
        return [r[0] for r in self.db.execute("SELECT id FROM passages WHERE file_id = ?", (file_id,))]

    def _clear(self, file_id: int, layer: str) -> None:
        ids = [(i,) for i in self._passages(file_id)]
        for table in LAYER_TABLES.get(layer, ()):
            self.db.executemany(f"DELETE FROM {table} WHERE rowid = ?", ids)
        if layer == "context":
            self.db.executemany("DELETE FROM context WHERE passage = ?", ids)
        elif layer == "translation":
            self.db.executemany("DELETE FROM machine_translation WHERE passage = ?", ids)
        elif layer.startswith("vectors:"):
            self.db.execute("DELETE FROM vectors WHERE file_id = ? AND layer = ?", (file_id, layer))
        self.db.execute("DELETE FROM layers WHERE file_id = ? AND layer = ?", (file_id, layer))

    def drop_layer(self, layer: str, files: Sequence[str] = ()) -> int:
        """Removes one layer, everywhere or for the named files. The source text and the other layers stay."""
        ids = [r[0] for r in self.db.execute("SELECT l.file_id FROM layers l JOIN files f ON f.id = l.file_id WHERE l.layer = ?"
                                             + (f" AND f.file IN ({','.join('?' * len(files))})" if files else ""), (layer, *files))]
        for file_id in ids:
            with self.db:
                self._clear(file_id, layer)
        return len(ids)

    def _drop(self, file: str) -> None:
        row = self.db.execute("SELECT id FROM files WHERE file = ?", (file,)).fetchone()
        if row:
            for layer in LAYER_TABLES:
                self._clear(row[0], layer)
            self.db.execute("DELETE FROM files WHERE id = ?", row)

    def _bind(self, file_id: int, rows: Sequence[Row]) -> None:
        self.db.execute("DELETE FROM map_rows WHERE file_id = ?", (file_id,))
        ids = {}
        for row in rows:
            ids[(row.entry, row.row_id)] = self.db.execute(
                "INSERT INTO map_rows (file_id, entry, row_id, author, work, role, date, names_division) VALUES (?,?,?,?,?,?,?,?)",
                (file_id, row.entry, row.row_id, row.author, row.work, row.role, row.date, int(row.names_division))).lastrowid
        bound: dict[str, list[Row]] = {}
        for pid, division in self.db.execute("SELECT id, division FROM passages WHERE file_id = ?", (file_id,)).fetchall():
            if division not in bound:
                bound[division] = catalog.bound_rows(rows, division)
            self.db.executemany("INSERT INTO bindings VALUES (?,?)", [(pid, ids[(b.entry, b.row_id)]) for b in bound[division]])

    def _write_words(self, file_id: int) -> None:
        self._clear(file_id, "words")
        for pid, language, text in self.db.execute("SELECT id, language, text FROM passages WHERE file_id = ?", (file_id,)).fetchall():
            if language in normalize.ENGLISH:
                self.db.execute("INSERT INTO fts_english (rowid, words) VALUES (?,?)", (pid, normalize.join_line_breaks(text)))
            else:
                self.db.execute("INSERT INTO fts_folded (rowid, words) VALUES (?,?)", (pid, normalize.keys(text, language)))
        self._stamp(file_id, "words", "library_search.normalize", code_revision("normalize.py"))

    def _write_context(self, file_id: int, rows: Sequence[Row], producer: str, headings: Mapping[str, str]) -> None:
        self._clear(file_id, "context")
        bound: dict[str, list[Row]] = {}
        for pid, passage_id, division, title in self.db.execute(
                "SELECT id, passage_id, division, division_title FROM passages WHERE file_id = ?", (file_id,)).fetchall():
            if division not in bound:
                bound[division] = catalog.bound_rows(rows, division)
            line = ". ".join(x for x in (context_line(bound[division], title, catalog.author_count(rows)), headings.get(passage_id, "")) if x)
            if line:
                self.db.execute("INSERT INTO context VALUES (?,?)", (pid, line))
                self.db.execute("INSERT INTO fts_context (rowid, words) VALUES (?,?)", (pid, line))
        self._stamp(file_id, "context", producer, catalog.rows_digest(rows)[:16])

    def _add(self, file: str, data: bytes, sha256: str, version: str, rows: list[Row], records: list[dict]) -> int:
        file_id = self.db.execute("INSERT INTO files (file, sha256, segmenter, format, rows_digest, passages) VALUES (?,?,?,?,?,?)",
                                  (file, sha256, version, FORMAT, catalog.rows_digest(rows), len(records))).lastrowid
        lines = line_numbers(data, [o for r in records for o in (r["byte_start"], max(r["byte_start"], r["byte_end"] - 1))])
        self.db.executemany(
            "INSERT INTO passages (file_id, passage_id, segment_id, words_hash, division, division_title, language, apparatus, speaker, ocr_score, "
            "byte_start, byte_end, line_start, line_end, text) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            ((file_id, stable, r["passage_id"], stable.rsplit("#", 1)[1].split(".")[0], str(r["division_locus"]), r["division_title"] or "", r["language"] or "und",
              int(bool(r["apparatus"])), (r["speaker"] or {}).get("state") or "unknown", r["ocr_score"], r["byte_start"], r["byte_end"],
              lines[r["byte_start"]], lines[max(r["byte_start"], r["byte_end"] - 1)], r["text"])
             for stable, r in zip(stable_ids(file, records), records)))
        self._stamp(file_id, "source", "answering_library.segment", version)
        self._bind(file_id, rows)
        self._write_words(file_id)
        self._write_context(file_id, rows, "corpus map and edition headings", {})
        return len(records)

    def build(self, files: Sequence[str], rows_by_file: Mapping[str, list[Row]], texts_dir: Path = paths.TEXTS_DIR,
              finished: "segments.FinishedRun | None" = None, prune: bool = False, progress=None) -> BuildReport:
        """Brings the named files up to date and leaves the rest alone; with `prune`, indexed files not named are removed."""
        started, report = time.monotonic(), BuildReport()
        known = {r[0]: r[1:] for r in self.db.execute("SELECT file, sha256, segmenter, format, rows_digest FROM files")}
        for number, file in enumerate(files, 1):
            data = (texts_dir / file).read_bytes()
            sha256, rows = hashlib.sha256(data).hexdigest(), list(rows_by_file.get(file, []))
            version, old = segments.segmenter_version(file), known.get(file)
            if old and old[:3] == (sha256, version, FORMAT):
                if old[3] == catalog.rows_digest(rows):
                    report.unchanged += 1
                    continue
                with self.db:
                    file_id = self.db.execute("SELECT id FROM files WHERE file = ?", (file,)).fetchone()[0]
                    self._bind(file_id, rows)
                    self._write_context(file_id, rows, "corpus map and edition headings", {})
                    for (layer,) in self.db.execute("SELECT layer FROM layers WHERE file_id = ? AND layer LIKE 'vectors:context:%'", (file_id,)).fetchall():
                        self._clear(file_id, layer)
                    self.db.execute("UPDATE files SET rows_digest = ? WHERE id = ?", (catalog.rows_digest(rows), file_id))
                report.rows_refreshed.append(file)
                continue
            records = finished.read(file, sha256) if finished else None
            if records is None:
                records = segments.cut(file, texts_dir, rows)
            with self.db:
                self._drop(file)
                report.passages += self._add(file, data, sha256, version, rows, records)
            (report.changed if old else report.added).append(file)
            if progress:
                progress(f"{number}/{len(files)} {file}: {len(records)} passages")
        if prune:
            for file in sorted(set(known) - set(files)):
                with self.db:
                    self._drop(file)
                report.removed.append(file)
        report.seconds = round(time.monotonic() - started, 1)
        return report

    def rebuild_words(self) -> int:
        """Makes the keyword tables again wherever the folding rules have changed since."""
        stale = [r[0] for r in self.db.execute("SELECT id FROM files WHERE id NOT IN (SELECT file_id FROM layers WHERE layer = 'words' AND revision = ?)",
                                               (code_revision("normalize.py"),))]
        for file_id in stale:
            with self.db:
                self._write_words(file_id)
        return len(stale)

    def add_headings(self, headings: Mapping[str, str], rows_by_file: Mapping[str, list[Row]], producer: str) -> int:
        """Adds a heading line of the caller's (by passage id) to the context layer of the files it touches."""
        marks = ",".join("?" * len(headings))
        touched = self.db.execute(f"SELECT DISTINCT f.id, f.file FROM passages p JOIN files f ON f.id = p.file_id WHERE p.passage_id IN ({marks})",
                                  list(headings)).fetchall()
        for file_id, file in touched:
            with self.db:
                self._write_context(file_id, rows_by_file.get(file, []), f"corpus map and edition headings; {producer}", headings)
        return len(touched)

    def add_translations(self, file: str, english: Mapping[str, str], producer: str, revision: str) -> None:
        """Stores machine translations by passage id, as search keys only."""
        file_id = self.db.execute("SELECT id FROM files WHERE file = ?", (file,)).fetchone()[0]
        ids = dict(self.db.execute("SELECT passage_id, id FROM passages WHERE file_id = ?", (file_id,)))
        with self.db:
            self._clear(file_id, "translation")
            for passage_id, text in english.items():
                self.db.execute("INSERT INTO machine_translation VALUES (?,?)", (ids[passage_id], text))
                self.db.execute("INSERT INTO fts_translation (rowid, words) VALUES (?,?)", (ids[passage_id], text))
            self._stamp(file_id, "translation", producer, revision)

    def _window_source(self, source: str, file_id: int, language: str) -> list[tuple[int, str, str]]:
        columns, join = {"text": ("'', p.text", ""), "context": ("coalesce(c.line, ''), p.text", "LEFT JOIN context c ON c.passage = p.id"),
                         "translation": ("'', t.english", "JOIN machine_translation t ON t.passage = p.id")}[source]
        return self.db.execute(f"SELECT p.id, {columns} FROM passages p {join} WHERE p.file_id = ? AND p.language = ? AND p.apparatus = 0 ORDER BY p.id",
                               (file_id, language)).fetchall()

    def embed(self, embedder, source: str = "text", languages: Sequence[str] = (), entries: Sequence[str] = (),
              files: Sequence[str] = (), progress=None) -> dict:
        """Adds the missing vectors file by file. It can be stopped between files, and a later run goes on from there."""
        layer = vector_layer(source, embedder.spec.key)
        where, params = ["p.apparatus = 0", "NOT EXISTS (SELECT 1 FROM vectors v WHERE v.file_id = p.file_id AND v.layer = ? AND v.language = p.language)"], [layer]
        for clause, values in (("p.language IN ({})", languages), ("f.file IN ({})", files),
                               ("p.file_id IN (SELECT file_id FROM map_rows WHERE entry IN ({}))", entries)):
            if values:
                where.append(clause.format(",".join("?" * len(values))))
                params += values
        if source == "translation":
            where.append("p.id IN (SELECT passage FROM machine_translation)")
        wanted = self.db.execute("SELECT DISTINCT f.id, f.file, p.language FROM passages p JOIN files f ON f.id = p.file_id "
                                 f"WHERE {' AND '.join(where)} ORDER BY f.file, p.language", params).fetchall()
        started, done = time.monotonic(), 0
        for number, (file_id, file, language) in enumerate(wanted, 1):
            owners, texts = [], []
            for pid, context, text in self._window_source(source, file_id, language):
                for window in windows(text, window_words("eng" if source == "translation" else language)):
                    owners.append(pid)
                    texts.append(f"{context}: {window}" if context else window)
            data = quantise(embedder.embed_passages(texts))
            with self.db:
                self.db.execute("INSERT INTO vectors VALUES (?,?,?,?,?,?)",
                                (file_id, layer, language, np.asarray(owners, dtype=np.int64).tobytes(), data.tobytes(), embedder.spec.dim))
                self._stamp(file_id, layer, embedder.spec.repo, embedder.spec.revision)
            done += len(texts)
            if progress:
                progress(f"{number}/{len(wanted)} {file} {language}: {len(texts)} windows, {done / max(time.monotonic() - started, 1e-9):.0f}/s")
        return {"groups": len(wanted), "windows": done, "seconds": round(time.monotonic() - started, 1)}

    def load_vectors(self, layer: str, language: str) -> tuple[np.ndarray, np.ndarray]:
        """The layer's stored vectors for one language as int8, with the internal passage id each belongs to."""
        owners, data = [], []
        for own, blob, dim in self.db.execute("SELECT owners, data, dim FROM vectors WHERE layer = ? AND language = ? ORDER BY file_id", (layer, language)):
            owners.append(np.frombuffer(own, dtype=np.int64))
            data.append(np.frombuffer(blob, dtype=np.int8).reshape(-1, dim))
        if not data:
            return np.zeros(0, dtype=np.int64), np.zeros((0, 1), dtype=np.int8)
        return np.concatenate(owners), np.concatenate(data)

    def resolve(self, passage_id: str) -> list[str]:
        """The passage ids now in the index for an id given out earlier: the id itself, or, when its file was renamed or its
        divisions renumbered, the passages that hold the same words, those of the same division first."""
        if self.db.execute("SELECT 1 FROM passages WHERE passage_id = ?", (passage_id,)).fetchone():
            return [passage_id]
        division, words = passage_id.split("#", 1)[1].rsplit("#", 1)
        words = words.split(".")[0]
        found = [r[0] for r in self.db.execute("SELECT passage_id FROM passages WHERE words_hash = ? ORDER BY passage_id", (words,))]
        same = [p for p in found if p.split("#", 1)[1].rsplit("#", 1)[0] == division]
        return same or found

    def status(self) -> dict:
        one = lambda sql: self.db.execute(sql).fetchone()[0]
        return {"index": str(self.path), "format": FORMAT, "files": one("SELECT count(*) FROM files"),
                "passages": one("SELECT count(*) FROM passages"),
                "languages": dict(self.db.execute("SELECT language, count(*) FROM passages WHERE apparatus = 0 GROUP BY language ORDER BY 2 DESC")),
                "layers": [dict(zip(("layer", "producer", "files", "made"), r)) for r in self.db.execute(
                    "SELECT layer, producer, count(*), max(made) FROM layers GROUP BY layer, producer ORDER BY layer")],
                "stale_layers": one("SELECT count(*) FROM layers l JOIN files f ON f.id = l.file_id WHERE l.source_sha256 <> f.sha256"),
                "vectors": [dict(zip(("layer", "language", "files", "windows"), r)) for r in self.db.execute(
                    "SELECT layer, language, count(*), sum(length(owners)) / 8 FROM vectors GROUP BY layer, language ORDER BY layer, 4 DESC")],
                "bytes": one("SELECT page_count * page_size FROM pragma_page_count(), pragma_page_size()")}


def vector_layer(source: str, model_key: str) -> str:
    if source not in VECTOR_SOURCES:
        raise ValueError(f"vectors are made from {', '.join(VECTOR_SOURCES)}, not {source}")
    return f"vectors:{source}:{model_key}/w{WINDOW_WORDS}"


def window_words(language: str) -> int:
    return DENSE_WINDOW_WORDS if language in DENSE_LANGUAGES else WINDOW_WORDS


def windows(text: str, size: int = WINDOW_WORDS) -> list[str]:
    """Even runs of at most `size` words."""
    words = normalize.join_line_breaks(text).split()
    count = max(1, -(-len(words) // size))
    step = max(1, -(-len(words) // count))
    return [" ".join(words[i:i + step]) for i in range(0, max(len(words), 1), step)]


def quantise(vectors: np.ndarray) -> np.ndarray:
    peak = np.abs(vectors).max(axis=1, keepdims=True)
    return np.round(vectors / np.where(peak == 0, 1, peak) * 127).astype(np.int8)


def restore(data: np.ndarray) -> np.ndarray:
    vectors = data.astype(np.float32)
    lengths = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / np.where(lengths == 0, 1, lengths)
