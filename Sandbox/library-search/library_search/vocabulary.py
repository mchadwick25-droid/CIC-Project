"""Search leads: from a visitor's word to the words the sources use. A lead widens a search; it is never a claim about history."""
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import yaml

from . import normalize, paths

LANGUAGES = ("eng", "lat", "grc", "syr")
_WORD = re.compile(r"[^\W_]+")


@dataclass(frozen=True)
class Lead:
    concept: str
    ask: tuple[str, ...]
    words: dict


class VocabularyError(ValueError):
    pass


def plain(word: str) -> str:
    """A rough stem, enough to match 'baptized' and 'baptizing' to 'baptize'."""
    w = normalize.fold(word)
    for ending in ("ings", "ing", "edly", "ed", "ies", "es", "s", "y", "e"):
        if w.endswith(ending) and len(w) - len(ending) >= 3:
            w = w[:-len(ending)]
            break
    return w[:-1] if len(w) > 4 and w[-1] == w[-2] else w


def _phrase(text: str) -> tuple[str, ...]:
    return tuple(plain(w) for w in _WORD.findall(text))


def parse(document: dict) -> tuple[Lead, ...]:
    leads, seen = [], set()
    for item in document.get("leads") or []:
        unknown = set(item) - {"concept", "ask", *LANGUAGES}
        if unknown:
            raise VocabularyError(f"{item.get('concept')}: unknown fields {sorted(unknown)}")
        if not item.get("concept") or not item.get("ask"):
            raise VocabularyError(f"a lead needs a concept and its ask words: {item}")
        if item["concept"] in seen:
            raise VocabularyError(f"{item['concept']} appears twice")
        seen.add(item["concept"])
        leads.append(Lead(item["concept"], tuple(item["ask"]), {k: tuple(item.get(k) or ()) for k in LANGUAGES}))
    return tuple(leads)


@lru_cache(maxsize=4)
def load(path: Path = paths.VOCABULARY) -> tuple[Lead, ...]:
    return parse(yaml.safe_load(path.read_text(encoding="utf-8")) or {})


def matches(query: str, leads: tuple[Lead, ...]) -> list[Lead]:
    """The leads one of whose ask words, or whole ask phrases, stands in the query."""
    words = _phrase(query)
    runs = {words[i:i + n] for n in (1, 2, 3, 4) for i in range(len(words) - n + 1)}
    return [lead for lead in leads if any(_phrase(a) in runs for a in lead.ask)]


def expand(query: str, language: str, leads: tuple[Lead, ...]) -> list[str]:
    """The source-language words that the query's leads add, in file order, once each."""
    return list(dict.fromkeys(w for lead in matches(query, leads) for w in lead.words.get(language, ())))
