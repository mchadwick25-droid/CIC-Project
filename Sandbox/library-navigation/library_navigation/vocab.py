"""The words that name a division, by kind, with their rank in a book."""
from __future__ import annotations

from functools import lru_cache

from .numerals import _edit_one, fold

KINDS: dict[str, dict[str, str]] = {
    "tome": {"": "tomus tome tomo tom volume volumen band deel tomvs том"},
    "part": {"eng": "part", "lat": "pars", "fra": "partie", "deu": "theil teil abtheilung abteilung", "ita": "parte", "nld": "afdeeling afdeling",
             "rus": "часть отдел отделение", "grc": "μερος", "pol": "czesc cast", "swe": "avdelning afdelning afdeling", "cym": "rhan"},
    "book": {"eng": "book", "lat": "liber lib libri", "fra": "livre", "deu": "buch", "ita": "libro", "nld": "boek", "rus": "книга",
             "grc": "βιβλιον βιβλοσ", "pol": "ksiega kniha", "swe": "bok bog", "cym": "llyfr", "por": "livro"},
    "treatise": {"eng": "treatise tract", "lat": "tractatus", "fra": "traite", "ita": "trattato", "deu": "traktat", "por": "tratado"},
    "dialogue": {"eng": "dialogue", "lat": "dialogus", "ita": "dialogo", "fra": "", "deu": "dialog"},
    "session": {"eng": "session", "lat": "sessio", "fra": "seance", "deu": "sitzung", "ita": "sessione", "spa": "sesion", "rus": "заседание деяние"},
    "act": {"lat": "actio"},
    "letter": {"eng": "letter epistle", "lat": "epistola epistula ep epist", "fra": "lettre epitre", "deu": "brief", "ita": "lettera",
               "spa": "carta", "rus": "письмо послание", "grc": "επιστολη", "nld": "", "swe": "bref brev", "pol": "list"},
    "homily": {"eng": "homily", "lat": "homilia", "fra": "homelie", "deu": "homilie", "ita": "omelia", "rus": "беседа", "grc": "ομιλια"},
    "sermon": {"eng": "sermon", "lat": "sermo", "fra": "", "deu": "predigt", "ita": "predica", "spa": "sermón", "por": "sermam sermao", "nld": "predikatie preek leerrede",
               "swe": "predikan", "pol": "kazanie", "cym": "pregeth", "rus": "проповедь"},
    "oration": {"eng": "oration discourse", "lat": "oratio", "fra": "discours", "deu": "rede", "ita": "orazione discorso", "rus": "слово речь", "grc": "λογοσ"},
    "lecture": {"eng": "lecture", "lat": "lectio praelectio", "deu": "vorlesung", "fra": "conference", "nld": "lezing"},
    "conference": {"eng": "conference", "lat": "collatio", "ita": "conferenza"},
    "meditation": {"eng": "meditation", "lat": "meditatio", "fra": "", "ita": "meditazione", "deu": "betrachtung"},
    "chapter": {"eng": "chapter chap", "lat": "caput cap capitulum capit", "fra": "chapitre chap", "deu": "kapitel capitel kap hauptstuck", "ita": "capitolo capo",
                "spa": "capitulo capitvlo", "nld": "hoofdstuk hoofdstvk kapittel", "rus": "глава", "grc": "κεφαλαιον κεφ", "pol": "rozdzial kapitola kapitula",
                "swe": "kapitlet", "cym": "pennod pen", "hrv": "poglavlje glava", "hun": "fejezet"},
    "distinction": {"eng": "distinction", "lat": "distinctio"},
    "question": {"eng": "question", "lat": "quaestio quaest interrogatio interr", "fra": "", "deu": "frage", "ita": "questione", "nld": "vraag vraghe vrage", "rus": "вопрос", "spa": "pregunta"},
    "psalm": {"eng": "psalm", "lat": "psalmus", "fra": "pseaume psaume", "ita": "salmo", "rus": "псалом", "grc": "ψαλμοσ"},
    "hymn": {"eng": "hymn ode", "lat": "hymnus", "fra": "hymne cantique", "swe": "psalmen"},
    "section": {"eng": "section sect sec", "lat": "sectio", "fra": "", "deu": "abschnitt", "ita": "sezione", "spa": "seccion"},
    "article": {"eng": "article art", "lat": "articulus", "fra": "", "deu": "artikel", "ita": "articolo", "spa": "articulo", "rus": "статья"},
    "canon": {"eng": "canon", "lat": "can", "deu": "kanon", "ita": "canone", "rus": "правило", "grc": "κανων"},
    "title": {"lat": "titulus tit", "fra": "titre", "ita": "titolo", "spa": "titulo", "deu": "titel"},
    "decree": {"eng": "decree", "lat": "decretum"},
    "consideration": {"eng": "consideration", "lat": "consideratio"},
    "vision": {"eng": "vision", "lat": "visio"},
    "instruction": {"eng": "instruction", "lat": "instructio", "fra": "leçon"},
    "dissertation": {"eng": "dissertation", "lat": "dissertatio"},
    "proposition": {"eng": "proposition", "lat": "propositio"},
    "demonstration": {"eng": "demonstration", "lat": "demonstratio"},
    "canto": {"eng": "canto"},
    "doctrine": {"lat": "doctrina"},
    "essay": {"eng": "essay"},
    "speech": {"eng": "speech"},
    "address": {"eng": "address"},
    "disputation": {"eng": "disputation", "lat": "disputatio"},
    "controversy": {"lat": "controuersia"},
    "century": {"eng": "century", "lat": "centuria"},
    "rule": {"lat": "regula", "eng": ""},
    "exercise": {"eng": "exercise", "lat": "exercitium exercitatio"},
    "lesson": {"eng": "lesson"},
    "conversation": {"eng": "conversation", "fra": "entretien"},
    "study": {"eng": "study"},
    "stage": {"spa": "estancia", "eng": "sketch"},
    "document": {"eng": "document", "fra": "", "lat": "documentum", "deu": "beilage", "ita": "documento"},
    "appendix": {"eng": "appendix", "fra": "appendice"},
    "fragment": {"eng": "fragment", "lat": "fragmentum", "fra": ""},
}
RANK = {k: i for i, k in enumerate(
    "tome part book treatise dialogue session act title letter homily sermon oration lecture speech address essay study century controversy disputation conference conversation meditation lesson exercise chapter "
    "distinction question psalm hymn section article canon decree consideration vision instruction dissertation proposition demonstration canto stage rule doctrine document appendix fragment number paragraph subnumber".split())}

WORDS: dict[str, tuple[str, str]] = {}
for _kind, _langs in KINDS.items():
    for _lang, _words in _langs.items():
        for _w in _words.split():
            WORDS.setdefault(fold(_w), (_kind, _lang))
_LONG = [w for w in WORDS if len(w) >= 6]
_FIVE = [w for w in "caput sermo book libro chap".split() if len(w) == 5]
ABBREVIATIONS = frozenset(w for w in WORDS if len(w) <= 5 and w in
                          "chap cap lib ep epist sect sec art can tit kap κεφ tom quaest pen list part pars".split())


@lru_cache(maxsize=200000)
def kind_of(word: str) -> tuple[str, str, float] | None:
    """(kind, language, weight) for a word that names a division, or None."""
    key = fold(word)
    hit = WORDS.get(key)
    if hit:
        return hit[0], hit[1], 1.0
    if len(key) == 5 and word.isupper():
        for w in _FIVE:
            if _edit_one(w, key):
                return WORDS[w][0], WORDS[w][1], 0.75
    if len(key) >= 6:
        for w in _LONG:
            if (w[0] == key[0] or w[1:] == key[1:]) and _edit_one(w, key):
                return WORDS[w][0], WORDS[w][1], 0.8
    return None


APPARATUS = {
    "preface": "preface praefatio vorwort voorrede prefazione prefacio prologo avantpropos avertissement avertissment предисловие forord foreword "
               "advertisement proemium prooemium aularede voorbericht vorrede prefatio предисловіе previlegio",
    "introduction": "introduction introductio einleitung inleiding introduzione introduccion prolegomena введение indledning inledning introductorynote "
                    "introductorynotice introducao generalintroduction",
    "contents": "contents tableofcontents tabledesmatieres inhalt inhaltsverzeichnis inhaltsuerzeichniss inhaltsuerzeichnis inhoud indice indicegeneral "
                "оглавление содержание tabladematerias innehall indhold contentsofuolumei tabledeschapitres",
    "index": "index generalindex indexrerum indexnominum indexnominumetrerum register namenregister sachregister personenregister tabledesnoms "
             "tablealphabetique указатель indexofnames indexofsubjects indexofscripturereferences indexrerumetuerborum indices",
    "bibliography": "bibliography bibliographie bibliografia literatur",
    "errata": "errata corrigenda addendaetcorrigenda erratum addenda corrigendaetaddenda erratacorrige",
    "glossary": "glossary glossarium glossar glossaire",
    "appendix": "appendix appendice anhang bijlagen appendices",
    "notes": "notes anmerkungen aanteekeningen",
}
APPARATUS_WORDS = {fold(w): k for k, ws in APPARATUS.items() for w in ws.split()}
