"""The script check on a passage reading card.

Anchors: every claim, the "doing" line and a named speaker carry an anchor,
words copied from the passage (the letter's opening or the edition's title,
for a speaker). The anchor must appear there word for word, with case,
accents, j/i and v/u set aside.

Names and numbers: every name, date and number in a line a voice could ever
see (speaker, claims, doing, misuse guards) must appear in the text the writer
was given (the edition's own title, the letter's opening, the passage and its
neighbors), as written, or as a word that begins with the same six letters
(Latin inflects names: "Cyprian", "Cypriano"), or as a word of the same first
two letters spelled at least 80% alike (the edition's capitals print MOVSES
for Moyses). A number word is supported when the text holds its Latin
numeral. Words for God, Christ and the church are exempt by a fixed list; a
capitalized word the vendored English prints in lower case is ordinary
English, not a name.

Horizon: those same lines carry no present-day framing and no year after the
world's window.

The perspective line is checked for names against the scholar's page. A card
with any fact fault is "flagged"; one with only faults of form (counts,
lengths, an unknown mode) is "form". This check is not the accuracy check:
every claim is also read against its passage (claimcheck).
"""
from __future__ import annotations

import difflib
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

from index.catalog import TEXTS_DIR

QUESTION_MAX_WORDS = 20
PERSPECTIVE_MAX_WORDS = 30
STEM = 6

COMMON_MIN = 3
COMMON_CORPUS = ("anf05_hippolytus-cyprian-caius-novatian.xml", "benson_cyprian-his-life-his-times-his-work_1897.txt")
SPELLING_MIN = 4
SPELLING_RATIO = 0.8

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


def _traced(entity: str, supplied: set[str]) -> str | None:
    """None when the entity is supported by the supplied words; else the reason."""
    folded = fold(entity)
    if folded in supplied or (folded.endswith("'s") and folded[:-2] in supplied):
        return None
    stem = folded[:STEM]
    if len(folded) >= STEM and any(w.startswith(stem) for w in supplied):
        return None
    if len(folded) >= SPELLING_MIN and any(
            w[:2] == folded[:2] and difflib.SequenceMatcher(None, w, folded).ratio() >= SPELLING_RATIO for w in supplied):
        return None
    value = _number_value(entity)
    if value is not None and not entity.isdigit():
        if any(w in supplied for w in LATIN_NUMERALS.get(value, ())) or any(roman_value(w) == value for w in supplied):
            return None
    return f"untraced:{entity}"


STATUSES = ("ok", "form", "flagged")
CLAIMS_MIN, CLAIMS_MAX = 1, 3
CLAIM_MAX_WORDS = 25
QUESTIONS_RANGE = (4, 8)
PLAIN_WORDS_RANGE = (5, 12)
NOT_FOR_RANGE = (1, 3)
ANCHOR_MIN_WORDS = 2
PRESENT_DAY = re.compile(
    r"\b(?:today|today's|todays|nowadays|modern|modernity|contemporary|present[- ]day|currently|our time|our day|"
    r"these days|in our|we now|historians?|scholars?|scholarship|later|latter[- ]day|afterwards? the church|"
    r"centur(?:y|ies)|medieval|middle ages|reformation|protestant\w*|catholics? today|"
    r"would (?:later )?(?:become|come to)|came to be|eventually|anachronis\w*|"
    r"the way (?:a|an|we|people|modern)|much like (?:a|an|our|today)|as we (?:would|do|say)|"
    r"reads? differently)\b", re.IGNORECASE)
_YEAR = re.compile(r"\b(\d{3,4})\b")


def _norm(text: str) -> str:
    return " ".join(fold(w) for w in _TOKEN.findall(text))


def anchored(anchor: str, text: str, min_words: int = ANCHOR_MIN_WORDS) -> bool:
    """An anchor holds when its words appear in order, word for word (case,
    accents, j/i and v/u set aside), in the text. A speaker's anchor may be
    the one word of their name."""
    words = _norm(anchor)
    return len(words.split()) >= min_words and f" {words} " in f" {_norm(text)} "


def horizon(text: str, window_end: int) -> list[str]:
    """Present-day framing, or a year after the world's window."""
    found = [f"present_day:{m.group(0)}" for m in PRESENT_DAY.finditer(text)]
    found += [f"after_window:{m.group(1)}" for m in _YEAR.finditer(text) if int(m.group(1)) > window_end]
    return found


def check_card(card: dict, given: dict, scholar_text: str, lead_ids: set[str], window_end: int) -> CheckResult:
    """given: what the writer was shown (header, opening, before, passage, after)."""
    from .cards import MODES, voice_fields
    reasons: list[str] = []
    fact: list[str] = []
    window = "\n".join(given.values())
    supplied = _words(window)
    passage = given["passage"]
    speaker = card.get("speaker") or {}
    if not isinstance(speaker, dict):
        fact.append("not_dict:speaker")
        speaker = {}
    if speaker.get("name") and not anchored(speaker.get("anchor", ""), given["opening"] + " " + passage + " " + given["header"], 1):
        fact.append("speaker_anchor_not_in_text")
    claims = card.get("claims") or []
    if not CLAIMS_MIN <= len(claims) <= CLAIMS_MAX:
        reasons.append(f"claims_count:{len(claims)}")
    for i, claim in enumerate(claims):
        if not isinstance(claim, dict):
            fact.append(f"not_dict:claims[{i}]")
            continue
        if not anchored(claim.get("anchor", ""), passage):
            fact.append(f"claims[{i}]:anchor_not_in_passage")
        if len(_TOKEN.findall(claim.get("text", ""))) > CLAIM_MAX_WORDS:
            reasons.append(f"claims[{i}]:too_long")
    doing = card.get("doing") or {}
    if doing.get("mode") not in MODES:
        reasons.append(f"doing_mode:{doing.get('mode')}")
    if doing.get("toward") and not anchored(doing.get("anchor", ""), passage):
        fact.append("doing:anchor_not_in_passage")
    for field, text in voice_fields(card):
        for entity in entities(text):
            problem = _traced(entity, supplied)
            if problem:
                fact.append(f"{field}:{problem}")
        fact += [f"{field}:{h}" for h in horizon(text, window_end)]
    for name, (low, high) in (("questions", QUESTIONS_RANGE), ("plain_words", PLAIN_WORDS_RANGE), ("not_for", NOT_FOR_RANGE)):
        items = card.get(name) or []
        if not isinstance(items, list) or not all(isinstance(x, str) for x in items):
            fact.append(f"not_list:{name}")
        elif not low <= len(items) <= high:
            reasons.append(f"{name}_count:{len(items)}")
    if any(len(_TOKEN.findall(q)) > QUESTION_MAX_WORDS for q in card.get("questions") or []):
        reasons.append("question_too_long")
    scholar_words = _words(scholar_text)
    for item in card.get("perspective") or []:
        if item.get("lead_id") not in lead_ids:
            fact.append(f"perspective_unknown_lead:{item.get('lead_id')}")
        framing = item.get("framing") or ""
        if len(_TOKEN.findall(framing)) > PERSPECTIVE_MAX_WORDS:
            reasons.append("perspective_too_long")
        for entity in entities(framing):
            if _traced(entity, scholar_words | supplied):
                fact.append(f"perspective:untraced:{entity}")
    status = "flagged" if fact else ("form" if reasons else "ok")
    return CheckResult(status, fact + reasons)
