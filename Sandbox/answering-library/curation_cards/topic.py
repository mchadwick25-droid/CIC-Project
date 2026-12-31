"""Which of a scholar's sections deal with a topic.

A topic is a set of word stems in the scholar's language and in the Latin the
scholar quotes. A section's score is its topic-stem hits per thousand words,
counted over its own lines (body and footnotes). A section is chosen when its
score is at least SELECT_FACTOR times the median score of the scholar's
sections and it holds at least MIN_HITS hits. The rule is fixed before the
scores are read; the report lists every section with its score, chosen or not.
"""
from __future__ import annotations

import re
import statistics
import unicodedata
from dataclasses import dataclass

SELECT_FACTOR = 2.0
MIN_HITS = 8

# "What did they believe about salvation?" as lpc's C4 cluster frames it:
# grace and works, sin and its inheritance, free will, falling and returning,
# baptism and new birth, penance, almsgiving for sin, the unforgivable sin.
SALVATION = {
    "eng": (
        "salvation", "saved", "saviour", "savior", "grace", "gracious", "sin", "sins", "sinner", "sinful",
        "forgive", "forgiven", "forgiveness", "remission", "pardon", "penance", "penitence", "penitent",
        "repent", "repentance", "lapsed", "lapse", "lapsi", "baptism", "baptise", "baptize", "baptized",
        "baptised", "baptismal", "rebaptism", "rebaptize", "regeneration", "regenerate", "laver", "alms",
        "almsgiving", "almsdeeds", "merit", "merits", "satisfaction", "absolution", "reconcile",
        "reconciliation", "restoration", "redemption", "redeem", "atonement", "judgment", "judgement",
        "eternal", "hell", "heaven", "damnation", "predestination", "elect", "election", "justification",
        "justify", "infant", "infants",
    ),
    "fra": (
        "salut", "sauve", "sauves", "grace", "graces", "peche", "peches", "pecheur", "pardon", "remission",
        "penitence", "penitent", "penitents", "tombes", "lapsi", "bapteme", "baptiser", "baptise", "baptises",
        "rebaptisation", "rebaptiser", "reconciliation", "reconcilies", "absolution", "satisfaction",
        "aumone", "aumones", "merite", "merites", "jugement", "eternel", "eternelle", "enfer", "redemption",
    ),
    "lat": (
        "salus", "salutem", "salutis", "salute", "gratia", "gratiam", "gratiae", "peccatum", "peccata",
        "peccatis", "peccatorum", "delicta", "delictis", "delictorum", "paenitentia", "paenitentiam",
        "poenitentia", "poenitentiam", "remissio", "remissionem", "remissam", "baptisma", "baptismum",
        "baptismi", "baptizare", "baptizati", "lapsi", "lapsis", "lapsorum", "eleemosyna", "eleemosynis",
        "eleemosynas", "satisfactio", "satisfactionem", "exomologesis", "exomologesin", "venia", "veniam",
        "uenia", "ueniam", "pax", "pacem", "communicatio", "lavacrum", "lauacrum",
    ),
}

_WORD = re.compile(r"[^\W\d_]+", re.UNICODE)


def fold(word: str) -> str:
    decomposed = unicodedata.normalize("NFKD", word.casefold())
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def topic_words(topic: dict[str, tuple[str, ...]]) -> frozenset[str]:
    return frozenset(fold(w) for words in topic.values() for w in words)


@dataclass
class SectionScore:
    locus: str
    title: str
    first_line: int
    last_line: int
    words: int
    hits: int
    chosen: bool = False

    @property
    def per_thousand(self) -> float:
        return 1000.0 * self.hits / self.words if self.words else 0.0


def score_text(text: str, words: frozenset[str]) -> tuple[int, int]:
    tokens = [fold(t) for t in _WORD.findall(text)]
    return len(tokens), sum(1 for t in tokens if t in words)


def score_sections(lines: list[str], sections: list[tuple[str, str, int, int]],
                   topic: dict[str, tuple[str, ...]] = SALVATION) -> list[SectionScore]:
    """sections: (locus, title, first_line, last_line), 1-based inclusive."""
    words = topic_words(topic)
    scores = []
    for locus, title, first, last in sections:
        n_words, hits = score_text("\n".join(lines[first - 1:last]), words)
        scores.append(SectionScore(locus, title, first, last, n_words, hits))
    rates = [s.per_thousand for s in scores if s.words >= 200]
    median = statistics.median(rates) if rates else 0.0
    for s in scores:
        s.chosen = s.hits >= MIN_HITS and s.per_thousand >= SELECT_FACTOR * median
    return scores


def median_rate(scores: list[SectionScore]) -> float:
    rates = [s.per_thousand for s in scores if s.words >= 200]
    return statistics.median(rates) if rates else 0.0
