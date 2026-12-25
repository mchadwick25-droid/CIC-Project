"""Search: a lens of language, entry and role is fixed first; keyword and meaning rank inside it; the rankings are joined and reranked.

Each language is searched on its own, because scores in different languages do not compare. No generative model is used.
"""
import re
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Mapping, Sequence

import numpy as np

from . import catalog, fuse, models, normalize, store, vocabulary
from .schemas import Hit, Neighbour, SearchResult

TRANSLATED = ("translation_words", "translation_meaning")
_WORD = re.compile(r"[^\W_]+")
_STOP = frozenset("""a about after all also am an and any are as at be been being but by can could did do does for from had has have he
    her him his how i if in into is it its me my no not of on one or our out she so some than that the their them then there these
    they this those to up us was we were what when where which who whom why will with would you your yours really think say said
    tell someone people person thing things ever much many get got going go just like make made s t don doesn didn""".split())


@dataclass(frozen=True)
class Settings:
    embedder: str = "bge-small-en-v1.5"
    embedder_by_language: Mapping[str, str] = field(default_factory=lambda: {"lat": "sphilberta", "grc": "sphilberta"})
    other_embedder: str = "multilingual-e5-small"
    reranker: str = "minilm-l6-msmarco"
    vector_source: str = "text"
    context_weight: float = 0.5
    weights: Mapping[str, float] = field(default_factory=lambda: {"words": 1.0, "meaning": 0.5})
    weights_without_leads: Mapping[str, float] = field(default_factory=lambda: {"words": 1.0, "meaning": 1.0})
    other_weights: Mapping[str, float] = field(default_factory=lambda: {"words": 0.25, "meaning": 1.0})
    rrf_k: int = 20
    depth: int = 100
    rerank_depth: int = 20
    rerank_share: float = 0.5


@dataclass(frozen=True)
class Lens:
    language: str
    entries: tuple[str, ...] = ()
    roles: tuple[str, ...] = ()
    files: tuple[str, ...] = ()


def terms(query: str) -> list[str]:
    return list(dict.fromkeys(w for w in _WORD.findall(query.casefold()) if w not in _STOP and len(w) > 1))


def names(query: str) -> list[str]:
    """The query's capitalised words, which a Latin-script source may spell the same way."""
    return list(dict.fromkeys(w for w in _WORD.findall(query) if w[0].isupper() and w.casefold() not in _STOP and len(w) > 2))


def match_string(words: Sequence[str]) -> str:
    """An FTS5 match string: each word or phrase quoted, joined by OR."""
    quoted = (" ".join(_WORD.findall(w)) for w in words)
    return " OR ".join(dict.fromkeys(f'"{w}"' for w in quoted if w))


class Searcher:
    def __init__(self, index: store.Index, models_root: Path | None, settings: Settings = Settings(), threads: int = 3,
                 leads: tuple | None = None):
        self.index, self.settings, self.models_root, self.threads = index, settings, models_root, threads
        self.leads = vocabulary.load() if leads is None else leads
        self._models: dict = {}
        self._vectors: dict = {}
        self._lens: dict = {}
        self._queries: dict = {}
        self._rerank_scores: dict = {}

    def model(self, name: str):
        if name not in self._models:
            self._models[name] = models.load(name, self.models_root, self.threads)
        return self._models[name]

    def lens_ids(self, lens: Lens) -> np.ndarray:
        if lens not in self._lens:
            where, params, join = ["p.language = ?", "p.apparatus = 0"], [lens.language], ""
            if lens.entries or lens.roles:
                join = "JOIN bindings b ON b.passage = p.id JOIN map_rows m ON m.id = b.map_row"
                for column, values in (("m.entry", lens.entries), ("m.role", lens.roles)):
                    if values:
                        where.append(f"{column} IN ({','.join('?' * len(values))})")
                        params += values
            if lens.files:
                where.append(f"p.file_id IN (SELECT id FROM files WHERE file IN ({','.join('?' * len(lens.files))}))")
                params += lens.files
            sql = f"SELECT DISTINCT p.id FROM passages p {join} WHERE {' AND '.join(where)} ORDER BY p.id"
            self._lens[lens] = np.array([r[0] for r in self.index.db.execute(sql, params)], dtype=np.int64)
        return self._lens[lens]

    def _word_scores(self, table: str, match: str, inside: set[int]) -> dict[int, float]:
        if not match:
            return {}
        return {pid: -value for pid, value in self.index.db.execute(f"SELECT rowid, bm25({table}) FROM {table} WHERE {table} MATCH ?", (match,))
                if pid in inside}

    def words(self, lens: Lens, words: Sequence[str], depth: int) -> list[int]:
        """Full-text ranking of the lens for any of the words; the context layer adds its own score by `context_weight`."""
        inside = set(self.lens_ids(lens).tolist())
        if lens.language in normalize.ENGLISH:
            scores = self._word_scores("fts_english", match_string(words), inside)
        else:
            scores = self._word_scores("fts_folded", match_string([normalize.keys(w, lens.language) for w in words]), inside)
        if self.settings.context_weight:
            for pid, value in self._word_scores("fts_context", match_string(words), inside).items():
                scores[pid] = scores.get(pid, 0.0) + self.settings.context_weight * value
        return sorted(scores, key=lambda i: (-scores[i], i))[:depth]

    def _matrix(self, lens: Lens, layer: str) -> tuple[np.ndarray, np.ndarray]:
        if (lens, layer) not in self._vectors:
            owners, data = self.index.load_vectors(layer, lens.language)
            keep = np.isin(owners, self.lens_ids(lens))
            self._vectors[(lens, layer)] = (owners[keep], store.restore(data[keep]))
        return self._vectors[(lens, layer)]

    def meaning(self, lens: Lens, query: str, depth: int, source: str | None = None) -> list[int]:
        """Passages by the cosine of their best window with the query."""
        english = lens.language in normalize.ENGLISH or source == "translation"
        name = self.settings.embedder if english else self.settings.embedder_by_language.get(lens.language, self.settings.other_embedder)
        owners, matrix = self._matrix(lens, store.vector_layer(source or self.settings.vector_source, models.SPECS[name].key))
        if not len(owners):
            return []
        if (name, query) not in self._queries:
            self._queries[(name, query)] = self.model(name).embed_query(query)
        scores = matrix @ self._queries[(name, query)]
        take = min(len(scores), depth * 4)
        best = np.argpartition(-scores, take - 1)[:take]
        order = best[np.lexsort((owners[best], -scores[best]))]
        return list(dict.fromkeys(owners[order].tolist()))[:depth]

    def weights(self, lens: Lens, query: str) -> Mapping[str, float]:
        """In English the word ranking outweighs meaning only when the word list gave it the sources' own words."""
        if lens.language not in normalize.ENGLISH:
            return self.settings.other_weights
        return self.settings.weights if vocabulary.expand(query, "eng", self.leads) else self.settings.weights_without_leads

    def rankings(self, lens: Lens, query: str) -> dict[str, list[int]]:
        s, english = self.settings, lens.language in normalize.ENGLISH
        leads = vocabulary.expand(query, "eng" if english else lens.language, self.leads)
        own = terms(query) if english else names(query) if lens.language not in store.DENSE_LANGUAGES else []
        made = {
            "words": lambda: self.words(lens, list(dict.fromkeys(own + leads)), s.depth),
            "meaning": lambda: self.meaning(lens, query, s.depth),
            "translation_words": lambda: self._translated(lens, terms(query), s.depth),
            "translation_meaning": lambda: self.meaning(lens, query, s.depth, "translation"),
        }
        found = {name: made[name]() for name, weight in self.weights(lens, query).items() if weight}
        return {name: ranking for name, ranking in found.items() if ranking}

    def _translated(self, lens: Lens, words: Sequence[str], depth: int) -> list[int]:
        scores = self._word_scores("fts_translation", match_string(words), set(self.lens_ids(lens).tolist()))
        return sorted(scores, key=lambda i: (-scores[i], i))[:depth]

    def texts(self, ids: Sequence[int]) -> list[tuple[str, str]]:
        found = {r[0]: r[1:] for r in self.index.db.execute(
            f"SELECT id, language, text FROM passages WHERE id IN ({','.join('?' * len(ids))})", list(ids))}
        return [found[i] for i in ids]

    def rerank_scores(self, query: str, ids: Sequence[int]) -> list[float]:
        """The reranker's score of each passage: its best window's."""
        name = self.settings.reranker
        missing = [i for i in ids if (name, query, i) not in self._rerank_scores]
        if missing:
            pairs = [(i, w) for i, (language, text) in zip(missing, self.texts(missing)) for w in store.windows(text, store.window_words(language))]
            for (i, _), value in zip(pairs, self.model(name).score(query, [w for _, w in pairs])):
                key = (name, query, i)
                self._rerank_scores[key] = max(value, self._rerank_scores.get(key, -1e9))
        return [self._rerank_scores[(name, query, i)] for i in ids]

    def rank(self, lens: Lens, query: str) -> tuple[list[tuple[int, float]], dict[str, list[int]], float | None]:
        """Internal ids best first with their joined score, the rankings behind them, and the best rerank score."""
        s = self.settings
        rankings = self.rankings(lens, query)
        joined, top = fuse.weighted_rrf(rankings, self.weights(lens, query), s.rrf_k), None
        if joined and s.reranker and s.rerank_share > 0 and lens.language in normalize.ENGLISH:
            head = [i for i, _ in joined[:s.rerank_depth]]
            values = self.rerank_scores(query, head)
            top = max(values)
            by_rerank = [i for _, i in sorted(zip(values, head), key=lambda t: (-t[0], t[1]))]
            joined = fuse.weighted_rrf({"first": head, "rerank": by_rerank}, {"first": 1 - s.rerank_share, "rerank": s.rerank_share}, 10
                                       ) + joined[s.rerank_depth:]
        return joined, rankings, top

    def search(self, query: str, languages: Sequence[str] = ("eng",), entries: Sequence[str] = (), roles: Sequence[str] = (),
               files: Sequence[str] = (), limit: int = 10, neighbours: bool = True) -> dict[str, SearchResult]:
        """One result list for each language asked for."""
        out = {}
        for language in languages:
            started = time.perf_counter()
            ranked, rankings, top = self.rank(Lens(language, tuple(entries), tuple(roles), tuple(files)), query)
            hits = tuple(self.hit(n, i, v, rankings, entries, neighbours) for n, (i, v) in enumerate(ranked[:limit], 1))
            leads = tuple(vocabulary.expand(query, "eng" if language in normalize.ENGLISH else language, self.leads))
            out[language] = SearchResult(query, language, hits, confidence(top), top, leads, round((time.perf_counter() - started) * 1000, 1))
        return out

    def hit(self, rank: int, pid: int, score: float, rankings: Mapping[str, Sequence[int]], entries: Sequence[str], neighbours: bool) -> Hit:
        db = self.index.db
        passage_id, file, file_id, division, title, language, start, a, b, text = db.execute(
            "SELECT p.passage_id, f.file, p.file_id, p.division, p.division_title, p.language, p.byte_start, p.line_start, p.line_end, p.text "
            "FROM passages p JOIN files f ON f.id = p.file_id WHERE p.id = ?", (pid,)).fetchone()
        rows = [catalog.Row(*r[:6], ("division",) if r[6] else ()) for r in db.execute(
            "SELECT m.entry, m.row_id, m.author, m.work, m.role, m.date, m.names_division FROM bindings b JOIN map_rows m ON m.id = b.map_row "
            "WHERE b.passage = ? ORDER BY m.entry", (pid,))]
        authors = db.execute("SELECT count(DISTINCT author) FROM map_rows WHERE file_id = ? AND author <> ''", (file_id,)).fetchone()[0]
        chosen = (catalog.named([r for r in rows if r.entry in entries], authors) or catalog.named(rows, authors)
                  or catalog.Row("", "", "", "", "", "", ()))
        author = catalog.display_name(chosen.author)
        role = next((r.role for r in rows if r.entry in entries), chosen.role)
        near = []
        for sql in ("byte_start < ? ORDER BY byte_start DESC", "byte_start > ? ORDER BY byte_start"):
            row = db.execute(f"SELECT passage_id, text FROM passages WHERE file_id = ? AND language = ? AND apparatus = 0 AND {sql} LIMIT 1",
                             (file_id, language, start)).fetchone() if neighbours else None
            near.append(Neighbour(*row) if row else None)
        found_by = tuple(name for name, ranking in rankings.items() if pid in ranking)
        return Hit(rank, round(float(score), 5), passage_id, file, a, b, division, title, language, author, chosen.work, chosen.date,
                   tuple(r.entry for r in rows), role, cite(author, chosen.work, title, division, file, a, b), text, near[0], near[1],
                   found_by, any(name in TRANSLATED for name in found_by))


def cite(author: str, work: str, title: str, division: str, file: str, line_start: int, line_end: int) -> str:
    """Author, work and heading, then the file, lines and division where the words stand."""
    heading = f'"{" ".join(title.split())[:120]}"' if title.strip() else ""
    lead = ", ".join(x for x in (author, work, heading) if x)
    lines = f"line {line_start}" if line_start == line_end else f"lines {line_start}-{line_end}"
    return f"{lead + ' ' if lead else ''}[{file}, {lines}, division {division}]"


STRONG, WEAK = 0.0, -5.0


def confidence(top: float | None) -> str:
    """How far the best rerank score suggests that the shelf holds an answer."""
    if top is None:
        return "not scored"
    return "strong" if top >= STRONG else "weak" if top < WEAK else "possible"


def with_settings(searcher: Searcher, **changes) -> Searcher:
    """The same searcher under other settings, sharing its models, vectors and caches."""
    other = Searcher.__new__(Searcher)
    other.__dict__.update(searcher.__dict__)
    other.settings = replace(searcher.settings, **changes)
    return other
