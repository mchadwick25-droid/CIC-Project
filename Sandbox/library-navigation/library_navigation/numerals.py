"""Numbers as headings print them: Roman, Arabic, Greek letters and ordinal
words, with the readings a scanning fault could hide.

readings(token) returns [(value, weight)]: 1.0 for a clean reading, less for a
repaired one. A caller picks among them by the sequence the numbers form."""
from __future__ import annotations

import re
import unicodedata
from functools import lru_cache
from itertools import product

CLEAN = 1.0
REPAIRED = 0.6
DOUBTFUL = 0.4
MAX_VALUE = 2500

_ROMAN = re.compile(r"^M{0,2}(?:CM|CD|D?C{0,4})(?:XC|XL|L?X{0,4})(?:IX|IV|V?I{0,4})$")
_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
_GREEK = {"α": 1, "β": 2, "γ": 3, "δ": 4, "ε": 5, "ϛ": 6, "ϟ": 90, "ζ": 7, "η": 8, "θ": 9, "ι": 10, "κ": 20,
          "λ": 30, "μ": 40, "ν": 50, "ξ": 60, "ο": 70, "π": 80, "ϙ": 90, "ρ": 100, "σ": 200, "ς": 6,
          "τ": 300, "υ": 400, "φ": 500, "χ": 600, "ψ": 700, "ω": 800}
_REPAIR = {
    "l": ("I",), "1": ("I",), "|": ("I",), "!": ("I",), "i": ("I",), "j": ("I",), "J": ("I",), "T": ("I",),
    "r": ("I",), "t": ("I",), "f": ("I",), "Í": ("I",), "Ì": ("I",), "í": ("I",), "ì": ("I",), "[": ("I",),
    "]": ("I",), "/": ("I",), "İ": ("I",), "Î": ("I",), "Ï": ("I",), "І": ("I",), "Ι": ("I",), "F": ("I",),
    "Y": ("V",), "v": ("V",), "y": ("V",), "U": ("V", "II"), "u": ("II", "V"), "H": ("II",), "h": ("II",),
    "n": ("II",), "N": ("II", "IV"), "m": ("III",), "K": ("X",), "x": ("X",), "k": ("X",), "Х": ("X",), "Χ": ("X",),
    "А": ("X",), "A": ("X",), "G": ("C",), "c": ("C",), "O": ("C",), "С": ("C",), "Ç": ("C",), "М": ("M",),
    "L": ("L", "I"), "I": ("I",), "V": ("V",), "X": ("X",), "C": ("C",), "D": ("D",), "M": ("M",), "d": ("D",),
    "W": ("VI",), "Ν": ("V",), "\\": ("I",), "'": ("",), "Z": ("X",), "У": ("V",), "П": ("II",), "Ш": ("III",), "Г": ("I",), "І": ("I",), "Т": ("I",), "Ѵ": ("V",), "Л": ("L",),
    }
_GREEK_REPAIR = str.maketrans({"1": "ι", "8": "β", "6": "ϛ", "A": "α", "B": "β", "E": "ε", "Z": "ζ", "H": "η", "I": "ι",
                               "K": "κ", "M": "μ", "N": "ν", "O": "ο", "P": "ρ", "T": "τ", "X": "χ", "F": "γ"})
_DIGIT_REPAIR = str.maketrans({"l": "1", "I": "1", "|": "1", "i": "1", "!": "1", "O": "0", "o": "0", "Q": "0",
                               "S": "5", "s": "5", "Z": "2", "z": "2", "B": "8", "б": "6", "J": "1"})


def fold(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower().replace("ß", "ss").replace("ſ", "s").replace("æ", "ae").replace("œ", "oe"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.replace("v", "u").replace("j", "i").replace("ς", "σ").replace("ø", "o")


def roman(tok: str) -> int | None:
    if not tok or len(tok) > 14 or not _ROMAN.match(tok):
        return None
    vals = [_VALUES[c] for c in tok]
    total = sum(-v if i + 1 < len(vals) and vals[i + 1] > v else v for i, v in enumerate(vals))
    return total or None


def to_roman(n: int) -> str:
    out = ""
    for v, r in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                 (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += r
            n -= v
    return out


def _ordinal_table() -> dict[str, int]:
    t: dict[str, int] = {}

    def add(words, value):
        for w in words:
            t.setdefault(fold(w), value)

    en_c = "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    en_o = "first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth".split()
    for i, (c, o) in enumerate(zip(en_c, en_o), 1):
        add([c, o], i)
    tens = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}
    for v, w in tens.items():
        add([w, w[:-1] + "ieth"], v)
        for i in range(9):
            add([w + en_c[i], w + en_o[i]], v + i + 1)
    la = ["prim", "secund", "terti", "quart", "quint", "sext", "septim", "octav", "non", "decim", "undecim", "duodecim"]
    for i, s in enumerate(la, 1):
        add([s + e for e in ("us", "a", "um", "i", "ae", "o", "am")], i)
    la_t = {20: "uicesim", 30: "tricesim", 40: "quadragesim", 50: "quinquagesim"}
    for e in ("us", "a", "um", "o", "i"):
        for i in range(3, 10):
            add([la[i - 1] + e + "decim" + e], 10 + i)
        for i, w in ((18, "duodeuicesim"), (19, "undeuicesim"), (20, "uigesim"), (30, "trigesim")):
            add([w + e], i)
        for v, w in la_t.items():
            add([w + e], v)
            for i in range(1, 10):
                add([w + e + la[i - 1] + e, w.replace("uices", "uiges").replace("trices", "triges") + e + la[i - 1] + e], v + i)
    it = ["prim", "second", "terz", "quart", "quint", "sest", "settim", "ottau", "non", "decim", "undecim", "duodecim"]
    for i, s in enumerate(it, 1):
        add([s + "o", s + "a"], i)
    for i in range(1, 10):
        add(["decimo" + it[i - 1] + "o", "decima" + it[i - 1] + "a", "uentesimo" + it[i - 1] + "o"], 10 + i)
        t[fold("uentesimo" + it[i - 1] + "o")] = 20 + i
    add(["uentesimo"], 20)
    add(["trentesimo"], 30)
    es = {1: "primer primero primera", 2: "segundo segunda", 3: "tercer tercero tercera terceiro terceira",
          4: "cuarto cuarta quarto", 5: "quinto quinta", 6: "sexto sexta sesto", 7: "septimo septima setimo setima",
          8: "octavo octava oitavo oitava", 9: "nono noveno nona novena", 10: "decimo decima", 11: "undecimo onceno",
          12: "duodecimo", 20: "vigesimo", 30: "trigesimo"}
    for v, ws in es.items():
        add(ws.split(), v)
        if v < 10:
            add(["decimo" + w for w in ws.split()], 10 + v)
            add(["vigesimo" + w for w in ws.split()], 20 + v)
    add(["primeiro", "primeira"], 1)
    de = {1: "erst", 2: "zweit", 3: "dritt", 4: "viert", 5: "fünft", 6: "sechst", 7: "siebent", 8: "acht", 9: "neunt",
          10: "zehnt", 11: "elft", 12: "zwölft", 13: "dreizehnt", 14: "vierzehnt", 15: "fünfzehnt", 16: "sechzehnt",
          17: "siebzehnt", 18: "achtzehnt", 19: "neunzehnt", 20: "zwanzigst", 30: "dreißigst", 40: "vierzigst", 50: "fünfzigst"}
    units = {1: "ein", 2: "zwei", 3: "drei", 4: "vier", 5: "fünf", 6: "sechs", 7: "sieben", 8: "acht", 9: "neun"}
    for v in (20, 30, 40, 50):
        for u, w in units.items():
            de[v + u] = w + "und" + de[v]
    for v, s in de.items():
        add([s + e for e in ("e", "er", "es", "en", "em")], v)
    add(["siebte", "siebter", "siebtes", "siebenter"], 7)
    add(["eilfte", "eilftes", "eilfter"], 11)
    nl = "eerste tweede derde vierde vijfde zesde zevende achtste negende tiende elfde twaalfde dertiende veertiende vijftiende zestiende zeventiende achttiende negentiende twintigste".split()
    for i, w in enumerate(nl, 1):
        add([w], i)
    fr = {1: "premier premiere", 2: "deuxieme second seconde", 3: "troisieme", 4: "quatrieme", 5: "cinquieme", 6: "sixieme",
          7: "septieme", 8: "huitieme", 9: "neuvieme", 10: "dixieme", 11: "onzieme", 12: "douzieme", 13: "treizieme",
          14: "quatorzieme", 15: "quinzieme", 16: "seizieme", 17: "dixseptieme", 18: "dixhuitieme", 19: "dixneuvieme",
          20: "vingtieme", 21: "vingtetunieme", 30: "trentieme", 40: "quarantieme"}
    for v, ws in fr.items():
        add(ws.split(), v)
        if 2 <= v <= 9:
            add(["vingt" + ws.split()[0], "vingt" + "&" + ws.split()[0]], 20 + v)
            add(["trente" + ws.split()[0]], 30 + v)
    ru = {1: "перв", 2: "втор", 3: "трет", 4: "четверт", 5: "пят", 6: "шест", 7: "седьм", 8: "восьм", 9: "девят",
          10: "десят", 11: "одиннадцат", 12: "двенадцат", 13: "тринадцат", 14: "четырнадцат", 15: "пятнадцат",
          16: "шестнадцат", 17: "семнадцат", 18: "восемнадцат", 19: "девятнадцат", 20: "двадцат"}
    for v, s in ru.items():
        add([s + e for e in ("ая", "ый", "ой", "ое", "ья", "ий", "ье", "ыи", "ои", "аго")], v)
    gr = {1: "πρωτ", 2: "δευτερ", 3: "τριτ", 4: "τεταρτ", 5: "πεμπτ", 6: "εκτ", 7: "εβδομ", 8: "ογδο", 9: "ενατ",
          10: "δεκατ", 11: "ενδεκατ", 12: "δωδεκατ"}
    for v, s in gr.items():
        add([s + e for e in ("οσ", "η", "α", "ον", "οη")], v)
    sv = {1: "första", 2: "andra andre anden", 3: "tredje tredie", 4: "fjerde fjärde", 5: "femte", 6: "sjette sjätte",
          7: "syvende sjunde", 8: "ottende åttonde", 9: "niende nionde", 10: "tiende tionde", 11: "ellevte elfte", 12: "tolvte tolfte"}
    for v, ws in sv.items():
        add(ws.split(), v)
    add(["første", "forste"], 1)
    hu = "elso masodik harmadik negyedik otodik hatodik hetedik nyolczadik kilenczedik tizedik tizenegyedik tizenkettodik tizenharmadik".split()
    for i, w in enumerate(hu, 1):
        add([w], i)
    pl = {1: "pierwszy pierwsza prvni", 2: "drugi druga druhy druha", 3: "trzeci trzecia treti", 4: "czwarty czwarta ctvrty ctvrta",
          5: "piąty piąta paty pata", 6: "szósty szósta sesty sesta", 7: "siódmy siódma sedmy sedma", 8: "ósmy ósma osmy osma"}
    for v, ws in pl.items():
        add(ws.split(), v)
    return t


ORDINALS = _ordinal_table()
_LONG_ORDINALS = [w for w in ORDINALS if len(w) >= 5]


def _edit_one(a: str, b: str) -> bool:
    """True when a and b differ by at most one letter."""
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    i = 0
    while i < min(la, lb) and a[i] == b[i]:
        i += 1
    return a[i + (la >= lb):] == b[i + (lb >= la):]


@lru_cache(maxsize=20000)
def ordinal(word: str) -> tuple[int, float] | None:
    key = re.sub(r"[^\w]", "", fold(word))
    if key in ORDINALS:
        return ORDINALS[key], CLEAN
    if len(key) >= 5:
        hits = {ORDINALS[w] for w in _LONG_ORDINALS if w[0] == key[0] and _edit_one(w, key)}
        if len(hits) == 1:
            return hits.pop(), REPAIRED
    return None


@lru_cache(maxsize=50000)
def readings(token: str) -> tuple[tuple[int, float], ...]:
    """Every value the token may print, best first."""
    t = token.strip(" .,:;)(*-—–_\"“”«»•^~=")
    if not t:
        return ()
    out: dict[int, float] = {}

    def put(v, w):
        if v and 0 < v <= MAX_VALUE and w > out.get(v, 0):
            out[v] = w

    digits = re.match(r"^(\d{1,4})(?:[a-z]|°|º|ª|st|nd|rd|th|e|er|ste|de)?$", t)
    if digits:
        put(int(digits.group(1)), CLEAN)
        return tuple(out.items())
    r = roman(t) or (roman(t.upper()) if t.islower() else None)
    if r:
        put(r, CLEAN)
    g = re.match(r"^([Ͱ-Ͽἀ-῿]{1,4})[ʹ΄'’′´`.\"]*$", t)
    if not g:
        lg = re.match(r"^([Ͱ-Ͽἀ-῿A-Z1-9]{1,3})[ʹ΄'’′´`\"]+$", t)
        if lg:
            letters = lg.group(1).translate(_GREEK_REPAIR)
            vals = [_GREEK.get(c, 0) for c in letters.lower()]
            if all(vals) and vals == sorted(vals, reverse=True):
                put(sum(vals), REPAIRED)
    if g:
        letters = [c for c in unicodedata.normalize("NFD", g.group(1).lower()) if c.isalpha()]
        s = "".join(letters)
        if s.startswith("στ"):
            put(6 + sum(_GREEK.get(c, 0) for c in s[2:]), CLEAN)
        elif s.endswith("στ"):
            put(6 + sum(_GREEK.get(c, 0) for c in s[:-2]), CLEAN)
        else:
            vals = [_GREEK.get(c, 0) for c in letters]
            if all(vals) and (vals == sorted(vals, reverse=True)):
                put(sum(vals), CLEAN)
    if len(t) <= 12:
        options = [_REPAIR.get(c) for c in t]
        if all(options):
            weight = DOUBTFUL if r or len(t) == 1 and t not in "l1|!iÍÌ" else REPAIRED
            size = 1
            for o in options:
                size *= len(o)
            if size <= 64:
                for combo in product(*options):
                    put(roman("".join(combo)), weight)
    if 1 <= len(t) <= 4 and any(c.isdigit() for c in t):
        d = t.translate(_DIGIT_REPAIR)
        if d.isdecimal():
            put(int(d), REPAIRED)
    if len(t) >= 3:
        o = ordinal(t)
        if o:
            put(*o)
    return tuple(sorted(out.items(), key=lambda kv: -kv[1]))
