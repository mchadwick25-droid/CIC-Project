"""The script check on a passage reading card.

Every name, date and number a card's own lines carry must appear in the text
the writer was given: the passage, its window, the letter's opening and the
work's header, as written or as a word that begins with the same six letters
(Latin inflects names: "Cyprian", "Cypriano"), or a word of the same first two
letters spelled at least 80% alike (the edition's capitals print MOVSES for
Moyses). A number word is supported when the text holds its Latin numeral. A
name in English that the Latin spells otherwise ("Carthage",
"Carthagine") is traced: the card's `traces` maps the card's form to the form
in the text, the text form must be found there verbatim, and the two must
share their first four letters, or the card's form must be a number whose
Latin numeral the text form is. Words for God, Christ and the church, which
every passage names in its own Latin, are exempt by a fixed list.

The perspective lines are checked the same way against the scholar's page.
Lengths are capped. A card with a fact fault (a name, date or number not
supported, a perspective lead that is not the passage's, the wrong work) is
"flagged": it stays in the log and out of the index. A card whose only faults
are of form (too long, too many sentences, too few questions) is "form": it is
counted and reported, and indexed.
"""
from __future__ import annotations

import difflib
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

from index.catalog import TEXTS_DIR

SAYS_MAX_WORDS = 60
SAYS_MAX_SENTENCES = 2
CARD_MAX_WORDS = 240
QUESTION_MAX_WORDS = 20
QUESTIONS_MIN, QUESTIONS_MAX = 2, 6
PERSPECTIVE_MAX_WORDS = 40
PREFIX = 3
STEM = 6

COMMON_MIN = 3
COMMON_CORPUS = ("anf05_hippolytus-cyprian-caius-novatian.xml", "benson_cyprian-his-life-his-times-his-work_1897.txt")
SIMILAR_RATIO = 0.6
SPELLING_MIN = 4
SPELLING_RATIO = 0.8
TEXT_FIELDS = ("who_speaks", "stance", "says", "doing", "read_with_note")
LIST_FIELDS = ("not_for", "questions")

EXEMPT = frozenset("""
god god's christ christ's lord lord's jesus church church's spirit holy gospel gospels scripture scriptures father son
bible christian christians christianity catholic old new testament latin english i amen satan devil
""".split())
SENTENCE_OPENERS = frozenset("""
a an the he she it they we you i this that these those his her its their our there here what how why can could did
do does is are was were who whom which where when would should will may might must not no one some any if in on at
for to by with from as but and or so after before because although though while during reading read using use someone anyone everyone nobody each
every all both none whoever
""".split())
NUMBER_WORDS = {
    "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
    "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
    "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100, "dozen": 12, "sixth": 6, "eighth": 8, "ninth": 9,
    "thousand": 1000, "first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "seventh": 7, "tenth": 10,
}
LATIN_NUMERALS = {
    1: ("unus", "una", "unum", "uni", "primus", "prima", "primum", "primo", "primi", "semel", "i"),
    2: ("duo", "duae", "duos", "duas", "duobus", "secundus", "secunda", "secundo", "bis", "alter", "altera"),
    3: ("tres", "tria", "trium", "tribus", "tertius", "tertia", "tertio", "ter"),
    4: ("quattuor", "quartus", "quarta", "quater"),
    5: ("quinque", "quintus", "quinta"),
    6: ("sex", "sextus", "sexta"),
    7: ("septem", "septimus", "septima", "septies", "septiens"),
    10: ("decem", "decimus", "decima"),
    8: ("octo", "octauus", "octaua"),
    9: ("nouem", "nonus", "nona"),
    11: ("undecim",), 12: ("duodecim",), 13: ("tredecim",), 14: ("quattuordecim",), 15: ("quindecim",),
    16: ("sedecim",), 17: ("septendecim",), 18: ("duodeuiginti",), 19: ("undeuiginti",), 20: ("uiginti",),
    30: ("triginta",), 40: ("quadraginta",), 50: ("quinquaginta",), 60: ("sexaginta",), 70: ("septuaginta",),
    80: ("octoginta",), 90: ("nonaginta",),
    100: ("centum",),
    1000: ("mille", "milia"),
}
FACT_REASONS = ("unknown_passage", "untraced", "trace_", "number_trace", "perspective", "wrong_work", "not_text", "not_list")
_TOKEN = re.compile(r"[^\W_]+(?:['’][^\W_]+)?", re.UNICODE)
_SENTENCE = re.compile(r"(?<=[.!?])\s+")


def fold(word: str) -> str:
    decomposed = unicodedata.normalize("NFKD", word.casefold().replace("’", "'"))
    return "".join(c for c in decomposed if not unicodedata.combining(c)).replace("j", "i").replace("v", "u")


def _words(text: str) -> set[str]:
    return {fold(t) for t in _TOKEN.findall(text)}


@dataclass
class CheckResult:
    status: str
    reasons: list[str]


@lru_cache(maxsize=1)
def common_words() -> frozenset[str]:
    """Words the vendored English (ANF 5 and Benson) prints in lower case at
    least COMMON_MIN times: ordinary English, not names. A capitalized card
    word in this set is not checked as a name."""
    counts: Counter = Counter()
    for name in COMMON_CORPUS:
        path = TEXTS_DIR / name
        if path.is_file():
            text = re.sub(r"<[^>]+>", " ", path.read_text(encoding="utf-8", errors="replace"))
            counts.update(w for w in re.findall(r"\b[a-z][a-z']+\b", text))
    return frozenset(w for w, n in counts.items() if n >= COMMON_MIN)


def _common(low: str) -> bool:
    words = common_words()
    if low in words:
        return True
    for suffix, repl in (("ing", ""), ("ing", "e"), ("s", ""), ("es", ""), ("ed", ""), ("ed", "e"), ("ly", "")):
        if low.endswith(suffix) and low[: -len(suffix)] + repl in words:
            return True
    return False


def roman_value(token: str) -> int | None:
    values = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}
    token = token.lower()
    if not token or any(c not in values for c in token):
        return None
    total = 0
    for i, c in enumerate(token):
        v = values[c]
        total += -v if i + 1 < len(token) and values[token[i + 1]] > v else v
    return total


IDIOMS = re.compile(r"\b(?:first|second|third) person\b|\bat first\b|\bfirst of all\b", re.IGNORECASE)


def entities(text: str) -> list[str]:
    """Names and numbers in a card line: capitalized words (a sentence's first
    word only when it is not a common opener), digits, and number words."""
    found = []
    text = IDIOMS.sub(" ", text)
    for sentence in _SENTENCE.split(text):
        tokens = _TOKEN.findall(sentence)
        for i, token in enumerate(tokens):
            low = token.casefold().replace("’", "'")
            if token.isdigit():
                found.append(token)
            elif low in NUMBER_WORDS:
                found.append(token)
            elif token[0].isupper():
                if low in EXEMPT or low.rstrip("'s") in EXEMPT:
                    continue
                if i == 0 and low in SENTENCE_OPENERS:
                    continue
                if _common(low):
                    continue
                found.append(token)
    return list(dict.fromkeys(found))


def _number_value(token: str) -> int | None:
    if token.isdigit():
        return int(token)
    return NUMBER_WORDS.get(token.casefold())


def _traced(entity: str, traces: dict[str, str], supplied: set[str]) -> str | None:
    """None when the entity is supported; else the reason it is not."""
    folded = fold(entity)
    if folded in supplied:
        return None
    stem = folded[:STEM]
    if len(folded) >= STEM and any(w.startswith(stem) for w in supplied):
        return None
    if len(folded) >= SPELLING_MIN and any(
            w[:2] == folded[:2] and difflib.SequenceMatcher(None, w, folded).ratio() >= SPELLING_RATIO for w in supplied):
        return None
    value = _number_value(entity)
    if value is not None and not entity.isdigit():
        if any(w in supplied for w in LATIN_NUMERALS.get(value, ())) or str(value) in supplied:
            return None
    if folded.endswith("'s") and folded[:-2] in supplied:
        return None
    trace = traces.get(entity) or traces.get(entity.rstrip("'s"))
    if not trace:
        return f"untraced:{entity}"
    trace_words = [fold(w) for w in _TOKEN.findall(trace)]
    if not trace_words or not all(w in supplied for w in trace_words):
        return f"trace_not_in_text:{entity}->{trace}"
    value = _number_value(entity)
    if value is not None:
        if any(w in LATIN_NUMERALS.get(value, ()) or w == str(value) or roman_value(w) == value for w in trace_words):
            return None
        return f"number_trace_mismatch:{entity}->{trace}"
    if any(w[:PREFIX] == folded[:PREFIX] or difflib.SequenceMatcher(None, w, folded).ratio() >= SIMILAR_RATIO
           for w in trace_words):
        return None
    return f"trace_unlike:{entity}->{trace}"


def check_card(card: dict, supplied_text: str, scholar_text: str, passage_ids: set[str], lead_ids: set[str]) -> CheckResult:
    reasons: list[str] = []
    if card.get("passage_id") not in passage_ids:
        reasons.append("unknown_passage")
    supplied = _words(supplied_text)
    traces = {str(k): str(v) for k, v in (card.get("traces") or {}).items()}
    words_total = 0
    for name in TEXT_FIELDS:
        value = card.get(name) or ""
        if not isinstance(value, str):
            reasons.append(f"not_text:{name}")
            continue
        words_total += len(_TOKEN.findall(value))
        for entity in entities(value):
            problem = _traced(entity, traces, supplied)
            if problem:
                reasons.append(f"{name}:{problem}")
    for name in LIST_FIELDS:
        items = card.get(name) or []
        if not isinstance(items, list) or not all(isinstance(x, str) for x in items):
            reasons.append(f"not_list:{name}")
            continue
        for item in items:
            words_total += len(_TOKEN.findall(item))
            for entity in entities(item):
                problem = _traced(entity, traces, supplied)
                if problem:
                    reasons.append(f"{name}:{problem}")
    says = card.get("says") or ""
    if not says.strip():
        reasons.append("says_empty")
    if len(_TOKEN.findall(says)) > SAYS_MAX_WORDS:
        reasons.append("says_too_long")
    if len([s for s in _SENTENCE.split(says.strip()) if s]) > SAYS_MAX_SENTENCES:
        reasons.append("says_too_many_sentences")
    questions = card.get("questions") or []
    if not QUESTIONS_MIN <= len(questions) <= QUESTIONS_MAX:
        reasons.append(f"questions_count:{len(questions)}")
    if any(len(_TOKEN.findall(q)) > QUESTION_MAX_WORDS for q in questions):
        reasons.append("question_too_long")
    if words_total > CARD_MAX_WORDS:
        reasons.append(f"card_too_long:{words_total}")
    scholar_words = _words(scholar_text)
    for item in card.get("perspective") or []:
        if item.get("lead_id") not in lead_ids:
            reasons.append(f"perspective_unknown_lead:{item.get('lead_id')}")
        framing = item.get("framing") or ""
        if len(_TOKEN.findall(framing)) > PERSPECTIVE_MAX_WORDS:
            reasons.append("perspective_too_long")
        for entity in entities(framing):
            if _traced(entity, {}, scholar_words | supplied):
                reasons.append(f"perspective:untraced:{entity}")
    fact = [r for r in reasons if any(k in r for k in FACT_REASONS)]
    return CheckResult("flagged" if fact else ("form" if reasons else "ok"), reasons)
