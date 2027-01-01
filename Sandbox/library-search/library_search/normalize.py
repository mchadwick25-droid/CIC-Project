"""Folding and light stemming for the keyword index. Each function maps source text and query words to the same keys."""
import re
import unicodedata

_WORD = re.compile(r"[^\W\d_]+(?:[̀-ͯܰ-݊]+[^\W\d_]*)*")
_LINE_BREAK_HYPHEN = re.compile(r"([a-zß-ÿ\u0370-\u03ff\u1f00-\u1fff])[-¬‐]\s+([a-zß-ÿ\u0370-\u03ff\u1f00-\u1fff])")
_LIGATURES = str.maketrans({"æ": "ae", "œ": "oe", "ǽ": "ae", "ſ": "s", "ß": "ss", "ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"})
_SYRIAC_POINTS = re.compile(r"[\u0730-\u074a\u070f\u0307\u0308\u0323\u0324\u0331]")

ENGLISH = ("eng", "enm")

_QUE_WORDS = frozenset("""atque quoque neque itaque absque apsque abusque adaeque adusque denique deque susque oblique peraeque
    plenisque quandoque quisque quaeque cuiusque cuique quemque quamque quaque quique quorumque quarumque quibusque quosque
    quasque quotusquisque quousque ubique undique usque uterque utique utroque utribique torque coque concoque contorque detorque
    decoque excoque extorque obtorque optorque retorque recoque attorque incoque intorque praetorque namque plerumque plerique
    pleraeque pleraque utrumque utramque utriusque""".split())
_LATIN_ENDINGS = tuple(sorted("""ibus ius ii iis ae am as em es ia is nt os ud um us a e i o u
    arum orum erum ium uum ebus abus ibus
    auit auerunt auerant auisse auisset abat abant abit abunt abitur atur antur are ari ate atis atus ata atum ati
    ebat ebant ebit ebunt etur entur ere eri ete etis
    iebat iebant iet ient itur untur ire iri ite itis unt ant ent
    andum andi ando endum endi endo antis antes antem ens ans entes entis entem entibus antibus
    imus amus emus issimus issima issimum issimi""".split(), key=lambda s: (-len(s), s)))
_GREEK_ENDINGS = tuple(sorted("""οσ ον ου ω οι ων οισ ουσ α ασ αν αι αισ η ησ ην ησι ησιν εσ ι σι σιν εωσ εισ εων εσι εσιν ει
    ματοσ ματι ματα ματων μασι μασιν μα υσ υν υοσ υι
    εισθαι εσθαι ασθαι ουσθαι ειν αν ουν ναι σαι ουσι ουσιν ομεν ετε εται ονται ομενοσ ομενου ομενον ομενοι ομενων ομενη
    οντοσ οντι οντα οντεσ οντων οντασ ουσα ουσαν ουσησ σασ σαντοσ σαντεσ σεν σε
    οτησ οτητοσ οτητι οτητα ικοσ ικη ικον ικου ικων""".split(), key=lambda s: (-len(s), s)))


def join_line_breaks(text: str) -> str:
    """Rejoins a lower-case word cut by a hyphen at a printed line's end."""
    return _LINE_BREAK_HYPHEN.sub(r"\1\2", text)


def strip_marks(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def fold(text: str) -> str:
    return strip_marks(text.casefold().translate(_LIGATURES))


def latin_key(word: str) -> str:
    w = fold(word).replace("j", "i").replace("v", "u")
    if w.endswith("que") and w not in _QUE_WORDS and len(w) > 5:
        w = w[:-3]
    for ending in _LATIN_ENDINGS:
        if w.endswith(ending) and len(w) - len(ending) >= 3:
            return w[:-len(ending)]
    return w


def greek_key(word: str) -> str:
    w = strip_marks(word.casefold()).replace("ς", "σ")
    for ending in _GREEK_ENDINGS:
        if w.endswith(ending) and len(w) - len(ending) >= 3:
            return w[:-len(ending)]
    return w


def syriac_key(word: str) -> str:
    return _SYRIAC_POINTS.sub("", word)


_KEYS = {"lat": latin_key, "grc": greek_key, "syr": syriac_key}


def key_function(language: str):
    return _KEYS.get(language, fold)


def words(text: str) -> list[str]:
    return _WORD.findall(unicodedata.normalize("NFC", text))


def keys(text: str, language: str) -> str:
    """The space-joined index keys of the text, in order."""
    if language == "syr":
        text = _SYRIAC_POINTS.sub("", text)
    function = key_function(language)
    return " ".join(function(w) for w in words(join_line_breaks(text)))
