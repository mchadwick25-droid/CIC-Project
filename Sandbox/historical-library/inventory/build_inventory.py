#!/usr/bin/env python3
"""Inventory of the Library: one CSV row per vendored file, and a summary of counts with definitions.

Reads cic/texts/, cic/corpus-map/, records/, packages/, the census, Build/ and Archive/.
Writes only files.csv and summary.json in the output folder. Needs Python 3.11+ and PyYAML.

    python build_inventory.py [--out DIR] [--limit N]

Every measured column states its method in METHODS, which is copied into summary.json.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import re
import statistics
import subprocess
import time
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[3]
TEXTS = REPO / "cic" / "texts"
MAP = REPO / "cic" / "corpus-map"
RECORDS = REPO / "records"
CENSUS = REPO / "cic-website" / "data" / "world-census.json"
OUT = REPO / "Build" / "Ministry" / "Features" / "Historical-Library" / "inventory"
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

MAP_NOT_BUCKETS = {"AUTHOR-IDS.yaml", "PAIRS.yaml", "UNATTRIBUTED.yaml", "WORKS.yaml"}
# Build and Archive files that list the Library mechanically; a mention there is not someone using the text.
LIBRARY_LISTS = re.compile(r"CORPUS-USE|DOWNLOAD-QUEUE|download-queue|WANTS-REGISTER|CFT-Wants|NEEDS-RULING|"
                           r"Library-Access-Gate|Historical-Library|/2026-[\d-]+_library|Source-Library/|"
                           r"corpus-map|LIBRARY-DECISION|Worklists/|records-by-world|year-audit|wanted-sources|BROWSER-FETCH")

PATHED = re.compile(r"cic/texts/([\w.\-]+\.(?:txt|xml))\b")
NAME = re.compile(r"(?<![\w.])([A-Za-z0-9][\w.\-]*\.(?:txt|xml))\b")
KEY = re.compile(r"^[ \t]*(Title|Creator|Creator\(s\)|Print Basis|Publisher|Publication Date|Rights|Rights basis|Language|Source|Source Collection|"
                 r"Translator|Editor|Provenance note|Content note|Host record|Credit|Attribution[\w ]*):[ \t]*(.*)$")
ALIAS = {"Creator(s)": "Creator", "Print Basis": "Publisher"}
RULE = re.compile(r"^\s*(?:-{3,}|_{5,}|={3,})\s*$")
YEAR = re.compile(r"\b(1[4-9]\d\d|20[0-2]\d)\b")
ARCHIVE = re.compile(r"archive\.org/(?:details|download|stream)/([\w.\-]+)|"
                     r"(?:archive\.org|Internet Archive)[\w' ]{0,12} items?\s+([A-Za-z0-9][\w.\-]{4,})", re.I)
URL = re.compile(r"https?://[^\s)>,;\"']+")
VOLUME = re.compile(r"(?:^|[-_])(?:v|vol|t|tom|tome|tomus|tomes|bd|band|pars|part|pt|livr|knj|d|deel|dl|ser|series|book|books|"
                    r"heft|fasc|cz|dil|sv|livro|libri|hom|no|nos|pg|pl)-?(?:\d+|[ivx]+)(?:-\d+|-[ivx]+)*(?=$|[-_])")
TRANSLATED = re.compile(r"translat|traduit|traduct|traduz|tradott|trad\.|[uü]bers|[üu]bertrag|rendered into|englished|"
                        r"versio\b|interpret(?:e|atus)|oversat|[oö]versatt|vertaald|перевод|przekład|přelož", re.I)
SLICE = re.compile(r"\bslice\b|partial extract|extracted as a line-range|line-range|\bexcerpts? (?:only|from)|"
                   r"only the (?:pages|chapters|sections)|PARTIAL\b|page range", re.I)
WHOLE = re.compile(r"reproduced whole|whole djvu|whole item|whole host (?:text|file)|reproduced in full|byte count|"
                   r"body (?:text )?(?:otherwise )?unaltered|extracted unaltered|unchanged apart|follows unchanged|whole text|"
                   r"(?:is reproduced after|follows) this header|text file (?:is )?reproduced|nothing (?:else )?(?:was|is) (?:removed|stripped)|"
                   r"whole PDF|the whole of the|raw, uncorrected djvu|OCR text (?:is )?unchanged|body text .{0,80}unaltered|reproduced unchanged", re.I)
DAMAGE = re.compile(r"incomplete|truncat|pages? (?:are |is )?(?:missing|lacking|wanting)|missing (?:pages|leaves)|breaks off|"
                    r"not in this (?:file|copy|scan)|lacks (?:the|its|pages)|leaves? (?:missing|wanting)", re.I)
OCR_GOOD = re.compile(r"\bOCR(?: quality)?[^.;]{0,40}?\b(clean|good|very good|readable|reads well|strong|excellent)\b|clean (?:djvu )?(?:OCR|transcription)", re.I)
OCR_BAD = re.compile(r"\bOCR(?: quality)?[^.;]{0,40}?\b(poor|garbled|noisy|bad|weak|rough|unusable|very noisy|heavily)\b|(?:noisy|rough|poor|garbled) OCR", re.I)
NOT_OCR = re.compile(r"not OCR|transcription|Gutenberg|wikisource|TEI|ThML|hand-?typed|proofread", re.I)
HEADING = re.compile(r"^[ \t]*(?:CHAPTER|Chapter|CHAP\.?|Chap\.|BOOK|Book|CAPUT|Caput|CAP\.?|Cap\.|LIBER|Liber|LIB\.|SECTION|Section|"
                     r"KAPITEL|Kapitel|CHAPITRE|Chapitre|CAP[IÍ]TULO|Cap[ií]tulo|CAPITOLO|Capitolo|HOOFDSTUK|Hoofdstuk|LIVRE|PSALM|"
                     r"Psalm|LETTER|Letter|SERMON|Sermon|HOMILY|Homily|EPISTOLA|Epistola|ГЛАВА|Глава|ΚΕΦΑΛΑΙΟΝ|KAPITOLA|ROZDZIA[ŁL]|"
                     r"§)\s*[\dIVXLCivxlc]{1,8}", re.M)
# Selected five-word runs: the same run in two files means shared text. One pattern a prefix, so each search is fast.
RUNS = {script: [re.compile(p + r"\W+\w+\W+\w+\W+\w+\W+\w+") for p in heads] for script, heads in {
    "LATIN": (r" qu[a-zà-ÿ]{5,}", r" vi[a-zà-ÿ]{5,}", r" zu[a-zà-ÿ]{5,}"), "GREEK": (r" πρ\w{5,}", r" qu[a-z]{5,}"),
    "CYRILLIC": (r" свя\w{3,}", r" при\w{4,}")}.items()}
WORD = re.compile(r"[^\W\d_]{4,}")
WORDS = re.compile(r"\w+")
TAG = re.compile(r"<[^>]+>")

STOP = {
    "eng": "the and of that with which was from they have were this their not but", "lat": "et in est non quod cum sed qui ad ut quae enim per autem",
    "fra": "les des dans une qui pour que est par sur avec plus cette aux", "deu": "und der die das nicht von den dem ist mit sich auch eine",
    "ita": "che di della per non del con una gli nel sono alla dei", "spa": "que los del las por con para una como sus pero más",
    "por": "que não uma para com dos por mais seu aos pela são foi", "nld": "het een van dat niet met voor zijn zij haar ook wordt",
    "swe": "och att som det för med den till icke ett han var", "dan": "og det som ikke til med den han var paa af der",
    "pol": "się nie jest że przez tak jego które oraz był dla jak", "ces": "se že jest jako byl které nebo pro tak jeho podle aby",
    "hun": "hogy nem egy meg volt mint csak ezt pedig azt vagy", "cym": "yn yr ei ar gan oedd hyn mae nid ond fel wedi",
    "isl": "og sem ekki til hann var það með fyrir þeir við", "fin": "ja että oli hän niin kuin mutta ovat sen siitä",
    "ron": "și din care pentru este cu nu mai lui sau prin", "hrv": "je se na su da kao što koji od nije ali bio",
    "enm": "þe þat ther hem hir ben yn thei whiche schal wyth", "nor": "og det ikke som til med han var efter blev",
}
STOP = {k: set(v.split()) for k, v in STOP.items()}
SCRIPTS = ("LATIN", "GREEK", "CYRILLIC", "ARMENIAN", "HEBREW", "ARABIC", "SYRIAC", "ETHIOPIC", "GEORGIAN", "COPTIC", "CJK",
           "CHEROKEE", "DEVANAGARI", "TAMIL", "MALAYALAM", "HANGUL", "HIRAGANA", "KATAKANA", "BENGALI", "THAI")
LANG_WORDS = {"english": "eng", "latin": "lat", "greek": "grc", "french": "fra", "german": "deu", "syriac": "syr", "spanish": "spa",
              "italian": "ita", "arabic": "ara", "russian": "rus", "coptic": "cop", "armenian": "hye"}

METHODS = {
    "words": "whitespace-separated tokens after decoding as UTF-8, including the project's own header; XML tags removed first",
    "format": "xml-thml, or xml-usfx for the one Bible; txt-tei if the plain-text file carries TEI/CTS markup; otherwise txt",
    "languages_stated": "ISO 639-3 codes at the head of the file's own Language line; empty when the file has none",
    "language_source": "header | filename (a code between title and edition) | assumed-eng (no statement; the Library's convention says English)",
    "language_detected": "commonest language by stop-words in five 24 kB samples, or the script when it is not Latin; a check, not an authority",
    "pub_year": "first four-digit year in Publication Date; else in the edition part of the file name",
    "translation_signal": "yes when the header's Title, Creator, Translator or Publisher names a translator or a translation. A lower bound",
    "completeness_stated": "slice = the file name or header says only part of an edition was taken; whole-item = the header says the host's item, or "
                           "its whole text, is reproduced; not-stated = neither. whole-item means the whole scanned volume, not the whole work",
    "gap_noted": "the header or registry uses words for missing pages, a truncation or a part not in the copy. Includes innocent mentions, such as an appendix "
                 "printed elsewhere; read the note",
    "multi_volume": "the file name carries a volume, part or tome number",
    "ocr_wordlike": "of words of 4+ letters in the samples, the share that occur in at least 8 Library files. Long-s errors that recur are not caught; "
                    "minority languages score low because few files share their words",
    "ocr_cleantoken": "of whitespace tokens in the samples, the share that are plain words or numbers once edge punctuation is removed",
    "ocr_band": "ocr_wordlike against the upper quartile of files in the same detected language: usual (within 0.08), below (0.08 to 0.20 under), "
                "far-below (more than 0.20 under); not-rated when fewer than 25 files share the language; unreadable-sample when no language could be "
                "recognised, which is either heavy OCR damage or a language outside the detector's list. A screen for choosing what to look at, not a verdict",
    "ocr_note": "the librarian's own words in the registry or header: good, poor, mixed (both) or none",
    "nonlatin_share": "share of sampled letters that are not in the Latin script",
    "script_lost": "the header lists a language written in another script (Greek, Syriac, Cyrillic and the like), yet under 2% of sampled letters are in any such "
                   "script: that part of the book was read as nonsense Latin letters, left out, or is printed in transliteration",
    "long_s_as_f": "English only: the old long s was read as f ('fhall', 'thofe') at least a quarter as often as the right spelling occurs",
    "structure": "xml or tei markup; headings = two or more chapter-type heading lines in the samples; described = no headings seen, but the registry "
                 "describes the sections in words; none",
    "map_rows": "assignment rows naming the file in the generated shelf files of cic/corpus-map/",
    "shelves": "census entries whose shelf file names it",
    "records_citing": "records that name the file, or cite a source record whose edition names it (source records themselves excluded)",
    "tree_pages": "census entries (traditions, people, councils) whose data names the file",
    "working_papers": "Build and Archive documents naming the file, leaving out the mechanical Library lists and the Library's own intake papers",
    "overlap": "five-word runs beginning with selected letter pairs are compared across files. near-duplicate: at least half of the smaller file's runs "
               "(and 15 or more) are in the other; partial: a tenth to a half. Different translations of one work, and badly scanned twins, are not caught",
    "edition_key": "file name with volume numbers removed: volumes of one set share it",
}


def load(path: Path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=LOADER)


def squeeze(s: object) -> str:
    return " ".join(str(s or "").split())


def parse_header(text: str, xml: bool) -> tuple[dict, int]:
    """Header fields and the offset at which the body starts."""
    if xml:
        head = text[:20000]
        found = {}
        for field, key in (("Title", "Title"), ("Creator", "Creator"), ("Publisher", "Publisher"), ("Rights", "Rights"),
                           ("Date", "Publication Date"), ("Language", "Language"), ("Source", "Source")):
            vals = [squeeze(html.unescape(v)) for v in re.findall(rf"<DC\.{field}[^>]*>([^<]*)<", head)]
            if any(vals):
                found[key] = "; ".join(dict.fromkeys(v for v in vals if v))[:600]
        return found, max(text.find("<ThML.body"), 0)
    fields, key, pos = {}, None, 0
    for n, line in enumerate(text[:40000].split("\n")):
        if RULE.match(line):
            if fields:
                return {k: squeeze(v) for k, v in fields.items()}, pos + len(line) + 1
            pos += len(line) + 1
            continue
        m = KEY.match(line)
        if m and ALIAS.get(m[1], m[1]) not in fields:
            key = ALIAS.get(m[1], m[1])
            fields[key] = m[2]
        elif key and line.strip():
            fields[key] += " " + line
        elif key and len(fields) >= 4 and "Provenance note" in fields:
            return {k: squeeze(v) for k, v in fields.items()}, pos
        elif n > 250:
            break
        pos += len(line) + 1
    return {k: squeeze(v)[:3000] for k, v in fields.items()}, 0


def stated_languages(value: str) -> list[str]:
    head = re.split(r"[(;.]", value, maxsplit=1)[0] if value else ""
    codes = re.findall(r"\b([a-z]{3})\b", head)
    codes = [{"ger": "deu", "fre": "fra"}.get(c, c) for c in codes if c not in ("and", "the", "see", "two", "old", "mid", "for", "non", "its")]
    if not codes:
        codes = [c for w, c in LANG_WORDS.items() if w in value.lower()]
    else:
        codes += re.findall(r";\s*([a-z]{3})\b(?=\s*[(;,]|$)", value)
    return list(dict.fromkeys(codes))


def samples(text: str, start: int) -> str:
    body = len(text) - start
    size = 24000
    if body <= size * 5:
        return text[start:]
    step = (body - size) // 6
    return "\n".join(text[start + step * i: start + step * i + size] for i in range(1, 6))


NON_LATIN = {"grc", "ell", "rus", "chu", "orv", "srp", "bul", "ukr", "syr", "ara", "hye", "xcl", "heb", "gez", "amh", "cop", "kat", "zho", "lzh", "jpn",
             "mal", "tam", "chr", "ota"}
LONG_S = re.compile(r"\b(?:fhall|thofe|thefe|fuch|himfelf|firft|moft|muft|alfo|themfelves|fhould|ufe|becaufe)\b", re.I)
SHORT_S = re.compile(r"\b(?:shall|those|these|such|himself|first|most|must|also|themselves|should|use|because)\b", re.I)


def detect(sample: str) -> tuple[str, str, float]:
    """Main script, language or script name, and the share of sampled letters outside the Latin script."""
    scripts = Counter()
    for ch in sample[::17]:
        if ch.isalpha():
            name = unicodedata.name(ch, "")
            scripts[next((s for s in SCRIPTS if name.startswith(s)), "OTHER")] += 1
    if not scripts:
        return "none", "none", 0.0
    outside = round(1 - (scripts["LATIN"] + scripts["OTHER"]) / sum(scripts.values()), 4)
    script = scripts.most_common(1)[0][0]
    if script != "LATIN":
        return script, script.lower(), outside
    words = Counter(w.lower() for w in re.findall(r"[^\W\d_]{2,}", sample))
    total = sum(words.values()) or 1
    score = {lang: sum(words[w] for w in stop) / total for lang, stop in STOP.items()}
    best = max(score, key=score.get)
    return script, best if score[best] > 0.03 else "unclear", outside


CLEAN = re.compile(r"^(?:[^\W\d_]+(?:['’\-][^\W\d_]+)*|\d[\d.,:\-]*)$")
EDGE = ".,;:!?()[]{}\"'“”‘’«»„*—–-¶§|•"


def clean_share(sample: str) -> float:
    tokens = [t.strip(EDGE) for t in sample.split()]
    tokens = [t for t in tokens if t]
    return round(sum(1 for t in tokens if CLEAN.match(t)) / len(tokens), 4) if tokens else 0.0


def front_matter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---[ \t]*(?:\n|\Z)", text, re.S)
    try:
        return (yaml.load(m[1], Loader=LOADER) or {}) if m else {}
    except yaml.YAMLError:
        return {}


def record_links(names: set[str]) -> dict:
    """What the records name, and how many of each kind exist."""
    recs, by_kind, by_world, broken = {}, Counter(), Counter(), Counter()
    for path in sorted(RECORDS.glob("*/*/*.md")):
        text = path.read_text(encoding="utf-8")
        meta = front_matter(text)
        world, kind = path.parts[-3], meta.get("record_type", path.parts[-2])
        if world == "fix":
            continue
        by_kind[kind] += 1
        by_world[world] += 1
        flat = re.sub(r"-\n\s*", "-", text)
        recs[meta.get("id", path.stem)] = (kind, meta, set(NAME.findall(flat)), world)
        for f in set(PATHED.findall(flat)) - names:
            broken[f] += 1
    source_files = {rid: {f for f in NAME.findall(squeeze(meta.get("edition"))) if f in names}
                    for rid, (kind, meta, _, _) in recs.items() if kind == "source"}
    citing, quotes, sources = defaultdict(set), defaultdict(set), defaultdict(set)
    worlds = defaultdict(set)
    for rid, (kind, meta, found, world) in recs.items():
        if kind == "source":
            for f in source_files[rid]:
                sources[f].add(rid)
                worlds[f].add(world)
            continue
        loci = " ".join(squeeze(s.get("locus")) for s in meta.get("sources") or [] if isinstance(s, dict))
        files = {f for f in NAME.findall(loci) if f in names}
        for s in meta.get("sources") or []:
            if isinstance(s, dict):
                files |= source_files.get(s.get("source_id"), set())
        for f in files:
            citing[f].add(rid)
            worlds[f].add(world)
            if kind == "quote":
                quotes[f].add(rid)
    vendored = Counter(str(meta.get("kind")) for k, meta, _, _ in recs.values() if k == "source")
    lines = sum(len(re.findall(r"\blines?\s+~?\d", " ".join(squeeze(s.get("locus")) for s in meta.get("sources") or [] if isinstance(s, dict))))
                for _, meta, _, _ in recs.values())
    loose = {rid for rid, (_, _, found, _) in recs.items() if found & names}
    return dict(citing=citing, quotes=quotes, sources=sources, worlds=worlds, broken=broken, by_kind=by_kind, by_world=by_world,
                source_kinds=vendored, line_citations=lines, names_any=loose)


def census_links(names: set[str]) -> dict:
    census = json.loads(CENSUS.read_text(encoding="utf-8"))
    pages, refs, broken, with_lines = defaultdict(set), Counter(), Counter(), 0

    def walk(node):
        nonlocal with_lines
        if isinstance(node, dict):
            if any(node.get(a) and node.get(b) for a, b in (("file", "lines"), ("originalFile", "originalLines"), ("englishFile", "englishLines"))):
                with_lines += 1
            for v in node.values():
                yield from walk(v)
        elif isinstance(node, list):
            for v in node:
                yield from walk(v)
        elif isinstance(node, str):
            yield from NAME.findall(node)

    for m in census["movements"]:
        for f in walk(m):
            if f in names:
                pages[f].add(m["id"])
                refs[f] += 1
            elif not f.endswith("_djvu.txt"):
                broken[f] += 1
    for key in ("edges", "stories", "riverCards", "eras"):
        for f in walk(census.get(key)):
            if f in names:
                refs[f] += 1
                pages[f].add(key)
            elif not f.endswith("_djvu.txt"):
                broken[f] += 1
    return dict(pages=pages, refs=refs, broken=broken, with_lines=with_lines,
                counts={k: len(census[k]) for k in ("movements", "edges", "stories", "eras")},
                kinds=Counter(m.get("kind") or "tradition" for m in census["movements"]))


def shelf_links(names: set[str]) -> dict:
    rows, shelves, works, authors, broken = Counter(), defaultdict(set), defaultdict(set), set(), set()
    roles, conf, optional, empty, total = Counter(), Counter(), Counter(), [], 0
    for path in sorted(MAP.glob("*.yaml")):
        if path.name in MAP_NOT_BUCKETS:
            continue
        bucket = load(path) or {}
        items = bucket.get("works") or []
        if not items:
            empty.append(path.stem)
        for r in items:
            f = r.get("source_file")
            total += 1
            roles[r.get("role")] += 1
            conf[r.get("confidence")] += 1
            for k in ("locus_ids", "date", "language", "voice_of", "documented_exchange"):
                optional[k] += k in r
            if f in names:
                rows[f] += 1
                shelves[f].add(path.stem)
            else:
                broken.add(str(f))
            title = re.sub(r"\W+", " ", unicodedata.normalize("NFKD", squeeze(r.get("work"))).encode("ascii", "ignore").decode().lower()).strip()
            works[r.get("author"), title].add(f)
            authors.add(r.get("author"))
    staged, staged_rows, line_loci = set(), 0, 0
    for path in sorted((MAP / "_staging").glob("*.yaml")):
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^source_file:\s*(\S+)", text, re.M)
        if m:
            staged.add(m[1].strip("'\""))
        staged_rows += len(re.findall(r"^\s*- row_id:", text, re.M))
        line_loci += len(re.findall(r"\blines?\s+(?:about\s+|~)?\d", text))
    return dict(rows=rows, shelves=shelves, works=works, authors=authors, broken=broken, roles=roles, conf=conf, optional=optional,
                empty=empty, total=total, staged=staged, staged_rows=staged_rows, staged_lines=line_loci)


def paper_links(names: set[str]) -> dict:
    found, scanned, broken = defaultdict(set), 0, defaultdict(set)
    cue = re.compile(r"\.(?:txt|xml)\b")
    for root in ("Build", "Archive"):
        for path in (REPO / root).rglob("*"):
            if path.suffix not in (".md", ".yaml", ".json", ".jsonl", ".csv", ".tsv") or not path.is_file():
                continue
            rel = path.relative_to(REPO).as_posix()
            if LIBRARY_LISTS.search(rel):
                continue
            scanned += 1
            text = path.read_text(encoding="utf-8", errors="replace")
            if cue.search(text):
                for f in set(NAME.findall(text)) & names:
                    found[f].add(rel)
                if root == "Build":
                    for f in set(PATHED.findall(text)) - names:
                        broken[f].add(rel)
    return dict(found=found, scanned=scanned, broken=broken)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--limit", type=int, default=0, help="only every Nth file, for a quick trial")
    args = ap.parse_args()
    t0 = time.time()
    paths = sorted(p for p in TEXTS.iterdir() if p.suffix in (".txt", ".xml"))
    names = {p.name for p in paths}
    registry = {e["filename"]: e for e in load(TEXTS / "REGISTRY.yaml")}
    recs, census, shelf, papers = record_links(names), census_links(names), shelf_links(names), paper_links(names)
    print(f"links read {time.time() - t0:.0f}s", flush=True)
    guides = {p.stem for p in (REPO / "cic/renderings/guides").glob("*.yaml")}
    curated = {p.stem for p in (REPO / "Sandbox/answering-library/curation").glob("*.yaml")}

    rows, df, sample_words, runs = [], Counter(), {}, {}
    for n, path in enumerate(paths[:: args.limit or 1]):
        raw = path.read_bytes()
        text = raw.decode("utf-8", "replace")
        xml = path.suffix == ".xml"
        head, start = parse_header(text, xml)
        note = squeeze(registry.get(path.name, {}).get("notes"))
        prov = head.get("Provenance note", "") + " " + head.get("Content note", "")
        plain = TAG.sub(" ", text) if xml else text
        part = samples(plain, 0 if xml else start)
        sample_words[path.name] = Counter(WORD.findall(part.lower()))
        df.update(sample_words[path.name].keys())
        script, lang, outside = detect(part)
        runs[path.name] = {hash(tuple(WORDS.findall(r))) for run in RUNS.get(script, RUNS["LATIN"]) for r in run.findall(plain)}
        stated = stated_languages(head.get("Language", ""))
        bits = path.stem.split("_")
        code = re.search(r"-((?:[a-z]{3})(?:-[a-z]{3})*)$", bits[1]) if len(bits) > 2 else None
        known = set(STOP) | {"grc", "ell", "syr", "cop", "ara", "gez", "hye", "xcl", "kat", "rus", "chu", "orv", "heb", "zho", "jpn", "ang", "gmh",
                             "nds", "gla", "gle", "srp", "bul", "ukr", "slk", "slv", "est", "lav", "lit", "amh", "nah", "que", "grn", "tur", "ota", "kor"}
        file_codes = [c for c in code[1].split("-") if c in known] if code else []
        langs, lang_src = (stated, "header") if stated else (file_codes, "filename") if file_codes else (["eng"], "assumed-eng")
        source = head.get("Source", "") + " " + head.get("Source Collection", "")
        aid = ARCHIVE.search(source) or ARCHIVE.search(" ".join(head.values())) or re.search(r"archive\.org item (?:id )?([\w.\-]{5,})()", note, re.I)
        aid = next((g for g in aid.groups() if g), "").rstrip(".") if aid else ""
        aid = aid if re.search(r"[\d_]|[a-z][A-Z]", aid) else ""
        url = URL.search(source)
        rights = head.get("Rights", "")
        low = rights.lower()
        family = ("cc-by-sa" if re.search(r"by-sa|sharealike|share-alike", low) else "cc-by" if re.search(r"cc[ -]by|creative commons attribution", low)
                  else "public-domain" if "public domain" in low or "pd-" in low else "other-stated" if rights else "none")
        date = YEAR.search(head.get("Publication Date", "")) or YEAR.search(bits[-1]) or re.search(r"(1[4-9]\d\d)", bits[-1])
        both = prov + " " + note
        state = ("slice" if SLICE.search(path.name) or SLICE.search(prov) else "whole-item" if WHOLE.search(both) else "not-stated")
        good, bad = bool(OCR_GOOD.search(both)), bool(OCR_BAD.search(both))
        tei = not xml and bool(re.search(r"urn:cts|<TEI|<div\b", text[:60000]))
        heads = len(HEADING.findall(part))
        people = " ".join(head.get(k, "") for k in ("Title", "Creator", "Translator", "Publisher"))
        rows.append({
            "path": f"cic/texts/{path.name}", "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "chars": len(text),
            "words": len(plain.split()), "format": ("xml-usfx" if "<usfx" in text[:5000] else "xml-thml") if xml else "txt-tei" if tei else "txt",
            "languages": "+".join(langs), "language_source": lang_src, "languages_stated": "+".join(stated),
            "language_detected": lang, "script": script.lower(),
            "title": head.get("Title", "")[:400], "author_slug": bits[0], "creator": head.get("Creator", "")[:400],
            "translator_editor": "; ".join(dict.fromkeys(re.findall(r"(?:translat\w*|edit(?:ed|or)|trans\.|ed\.)[^;.]{0,160}", head.get("Creator", ""), re.I)))[:300],
            "pub_year": (date[1] if date else ""), "publisher": head.get("Publisher", "")[:200],
            "archive_id": aid, "source_url": url[0].rstrip(".") if url else "",
            "rights_class": family, "rights_stated": rights[:200], "header_present": "yes" if head.get("Title") and rights else "no",
            "translation_signal": "yes" if TRANSLATED.search(people) else "", "completeness_stated": state,
            "gap_noted": "yes" if DAMAGE.search(both) else "",
            "multi_volume": "yes" if VOLUME.search(path.stem) else "", "edition_key": re.sub(r"[-_]{2,}", "_", VOLUME.sub("", path.stem)),
            "date_added": str(registry.get(path.name, {}).get("date_added", ""))[:12],
            "map_rows": shelf["rows"][path.name], "shelves": ";".join(sorted(shelf["shelves"].get(path.name, ()))),
            "staged": "yes" if path.name in shelf["staged"] else "", "source_records": len(recs["sources"].get(path.name, ())),
            "records_citing": len(recs["citing"].get(path.name, ())), "quote_records": len(recs["quotes"].get(path.name, ())),
            "worlds_citing": ";".join(sorted(recs["worlds"].get(path.name, ()))), "tree_pages": len(census["pages"].get(path.name, ())),
            "tree_refs": census["refs"][path.name], "working_papers": len(papers["found"].get(path.name, ())),
            "ocr_wordlike": 0.0, "ocr_cleantoken": clean_share(part), "ocr_band": "",
            "ocr_note": "mixed" if good and bad else "good" if good else "poor" if bad else "",
            "nonlatin_share": outside, "script_lost": "yes" if set(langs) & NON_LATIN and outside < 0.02 else "",
            "long_s_as_f": "yes" if langs == ["eng"] and (bad_s := len(LONG_S.findall(part))) >= 8 and bad_s > len(SHORT_S.findall(part)) * 0.25 else "",
            "text_origin": "transcription-or-markup" if xml or tei or NOT_OCR.search(source + " " + head.get("Provenance note", "")[:300]) else "ocr-or-unstated",
            "structure": "xml" if xml else "tei" if tei else "headings" if heads >= 2 else "described" if "READER: sections" in note else "none",
            "replacement_chars": text.count("\ufffd"), "finding_guide": "yes" if path.stem in guides else "", "curated_divisions": "yes" if path.stem in curated else "",
            "overlap_class": "", "overlap_group": "", "overlap_with": "",
        })
        if n % 500 == 0:
            print(f"{n} files {time.time() - t0:.0f}s", flush=True)

    by_lang = defaultdict(list)
    for r in rows:
        name = Path(r["path"]).name
        c = sample_words[name]
        total = sum(c.values())
        r["ocr_wordlike"] = round(sum(v for w, v in c.items() if df[w] >= 8) / total, 4) if total else 0.0
        by_lang[r["language_detected"]].append(r["ocr_wordlike"])
    typical = {k: statistics.quantiles(v, n=4)[2] for k, v in by_lang.items() if len(v) >= 25 and k != "unclear"}
    for r in rows:
        ref = typical.get(r["language_detected"])
        q = r["ocr_wordlike"]
        r["ocr_band"] = "unreadable-sample" if r["language_detected"] in ("unclear", "none") else "not-rated" if ref is None else \
            "usual" if q >= ref - 0.08 else "below" if q >= ref - 0.20 else "far-below"

    where = defaultdict(list)
    for name, hs in runs.items():
        for h in hs:
            where[h].append(name)
    pairs = Counter()
    for fs in where.values():
        if 1 < len(fs) <= 12:
            for i, a in enumerate(fs):
                for b in fs[i + 1:]:
                    pairs[a, b] += 1
    parent = {name: name for name in runs}

    def root(x: str) -> str:
        while parent[x] != x:
            x = parent[x]
        return x

    partner, near, partial = defaultdict(list), [], []
    for (a, b), shared in pairs.items():
        small = min(len(runs[a]), len(runs[b]))
        share = shared / small if small else 0
        if shared >= 15 and share >= 0.1:
            (near if share >= 0.5 else partial).append((round(share, 3), shared, a, b))
            partner[a].append((share, b))
            partner[b].append((share, a))
            if share >= 0.5:
                parent[root(a)] = root(b)
    groups = defaultdict(list)
    for name in runs:
        groups[root(name)].append(name)
    multi = [sorted(g) for g in groups.values() if len(g) > 1]
    gid = {name: f"G{i:03d}" for i, g in enumerate(sorted(multi), 1) for name in g}
    for r in rows:
        name = Path(r["path"]).name
        best = sorted(partner.get(name, ()), reverse=True)[:5]
        r["overlap_with"] = ";".join(f"{b}:{s:.2f}" for s, b in best)
        r["overlap_class"] = "near-duplicate" if name in gid else "partial" if best else ""
        r["overlap_group"] = gid.get(name, "")

    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "files.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    def count(key: str) -> dict:
        return dict(Counter(r[key] or "(blank)" for r in rows).most_common())

    def many(test) -> int:
        return sum(1 for r in rows if test(r))

    try:
        tracked = subprocess.run(["git", "ls-files", "cic/texts"], cwd=REPO, capture_output=True, text=True, check=True).stdout.split("\n")
        tracked = {Path(p).name for p in tracked if p.endswith((".txt", ".xml"))}
    except (OSError, subprocess.CalledProcessError):
        tracked = set()
    used = lambda r: r["records_citing"] or r["source_records"] or r["tree_pages"]  # noqa: E731
    ids = Counter(r["archive_id"] for r in rows if r["archive_id"])
    shas = Counter(r["sha256"] for r in rows)
    lang_any = Counter(c for r in rows for c in r["languages"].split("+"))
    lang_main = Counter(r["languages"].split("+")[0] for r in rows)
    lang_words = Counter()
    for r in rows:
        lang_words[r["languages"].split("+")[0]] += r["words"]
    eds = Counter(r["edition_key"] for r in rows)
    titles = defaultdict(set)
    for r in rows:
        bits = r["edition_key"].split("_")
        if len(bits) > 2:
            titles[bits[0], re.sub(r"(?:-[a-z]{3}){1,3}$", "", bits[1])].add(bits[-1])

    def item(value, definition):
        return {"value": value, "definition": definition}

    summary = {
        "generated_by": "Sandbox/historical-library/inventory/build_inventory.py",
        "methods": METHODS,
        "counts": {
            "files": item(len(rows), "files ending .txt or .xml directly in cic/texts/ (the Library's own notes and registry left out)"),
            "files_second_method": item({"git_tracked": len(tracked), "registry_rows": len(registry), "on_disk_not_in_registry": sorted(names - set(registry)),
                                         "registry_not_on_disk": sorted(set(registry) - names)}, "the same count from git's index and from REGISTRY.yaml"),
            "bytes": item(sum(r["bytes"] for r in rows), "bytes on disk"),
            "words": item(sum(r["words"] for r in rows), METHODS["words"]),
            "median_words": item(int(statistics.median(r["words"] for r in rows)), "median words in a file"),
            "distinct_editions": item(len(eds), "distinct edition_key values: volumes of one printed set count once. An estimate from file names"),
            "multi_volume_files": item(many(lambda r: r["multi_volume"]), METHODS["multi_volume"]),
            "works_labelled": item(len(shelf["works"]), "distinct (author, work title) pairs on the shelves. One work under two titles counts twice; a work on no "
                                                       "shelf is not counted"),
            "works_labelled_in_two_or_more_files": item(sum(1 for v in shelf["works"].values() if len(v) > 1), "shelf titles, same author and same wording, that stand in two or more files: a "
                                                       "floor for works held in more than one edition or volume"),
            "author_title_in_two_or_more_editions": item(len([1 for v in titles.values() if len(v) > 1]), "file names with the same author and title part, volumes and language codes removed, but a different edition part"),
            "authors_on_shelves": item(len(shelf["authors"]), "distinct author slugs on shelf rows"),
            "author_slugs_in_filenames": item(len({r["author_slug"] for r in rows}), "distinct first parts of file names: authors, bodies, or titles of anonymous works"),
            "works_registry": item(len(load(MAP / "WORKS.yaml")["works"]), "hand-made work entries in WORKS.yaml, the only place editions of one work are joined"),
            "translation_signal": item(many(lambda r: r["translation_signal"]), METHODS["translation_signal"]),
            "non_english_files": item(many(lambda r: "eng" not in r["languages"]), "files whose languages do not include English"),
            "completeness": item(count("completeness_stated"), METHODS["completeness_stated"]),
            "formats": item(count("format"), METHODS["format"]),
            "text_origin": item(count("text_origin"), "ThML, TEI, or a header that says transcription, against everything else, which is scanned-page OCR or says nothing"),
            "language_source": item(count("language_source"), METHODS["language_source"]),
            "languages_any": item(dict(lang_any.most_common()), "files in which the language is stated or assumed, in any position; a file counts under each"),
            "languages_first": item(dict(lang_main.most_common()), "files by first language"),
            "words_by_first_language": item(dict(lang_words.most_common()), "words by first language"),
            "language_detected": item(count("language_detected"), METHODS["language_detected"]),
            "assumed_english_not_detected_english": item(sorted(Path(r["path"]).name + " -> " + r["language_detected"] for r in rows
                                                                if r["language_source"] == "assumed-eng" and r["language_detected"] != "eng"), "files that state no language and do not test as English"),
            "metadata": item({k: many(lambda r, k=k: r[k]) for k in ("title", "creator", "translator_editor", "pub_year", "publisher", "archive_id", "source_url", "date_added", "rights_stated", "languages_stated")},
                             "files with a value in each field, parsed from the file's own header"),
            "host_locator": item(many(lambda r: r["archive_id"] or r["source_url"]), "files whose header gives a host item id or a web address"),
            "header_present": item(count("header_present"), "a Title and a Rights line were read"),
            "rights": item(count("rights_class"), "licence family read from the file's own rights line"),
            "pub_year_by_half_century": item(dict(sorted(Counter(f"{int(r['pub_year']) // 50 * 50}" if r["pub_year"] else "none" for r in rows).items())), METHODS["pub_year"]),
            "pub_year_after_1930": item(sorted(f"{r['pub_year']} {Path(r['path']).name} [{r['rights_class']}]" for r in rows if r["pub_year"] and int(r["pub_year"]) > 1930), "files whose stated year is after 1930"),
            "structure": item(count("structure"), METHODS["structure"]),
            "curated_divisions": item(len(curated), "files with a hand-checked division plan in Sandbox/answering-library/curation/"),
            "finding_guides": item(len(guides), "texts with a finding guide in cic/renderings/guides/"),
            "ocr_band": item(count("ocr_band"), METHODS["ocr_band"]),
            "ocr_note": item(count("ocr_note"), METHODS["ocr_note"]),
            "ocr_note_against_score": item({k: round(statistics.median(v), 3) for k, v in
                                            {n: [r["ocr_wordlike"] for r in rows if r["ocr_note"] == n and r["language_detected"] == "eng"] for n in ("good", "mixed", "poor")}.items() if v},
                                           "English files only: median ocr_wordlike for files the librarian called good, mixed or poor. A test of the score"),
            "ocr_band_by_language": item({k: dict(Counter(r["ocr_band"] for r in rows if r["language_detected"] == k)) for k in typical}, "the same bands, by detected language"),
            "script_lost": item(many(lambda r: r["script_lost"]), METHODS["script_lost"]),
            "script_lost_of": item(many(lambda r: set(r["languages"].split("+")) & NON_LATIN), "files whose header lists a language in another script"),
            "long_s_as_f": item(many(lambda r: r["long_s_as_f"]), METHODS["long_s_as_f"]),
            "gap_noted": item(many(lambda r: r["gap_noted"]), METHODS["gap_noted"]),
            "shelf_rows": item(shelf["total"], "assignment rows on all shelf files"),
            "shelves": item({"with_rows": len({s for v in shelf["shelves"].values() for s in v}), "empty": len(shelf["empty"])}, "shelf files in cic/corpus-map/"),
            "shelf_roles": item(dict(shelf["roles"]), "rows by role"),
            "shelf_confidence": item(dict(shelf["conf"]), "rows by confidence"),
            "shelf_optional_fields": item(dict(shelf["optional"]), "rows that carry each optional field"),
            "shelf_files_per": item(dict(sorted(Counter(min(len(v), 10) for v in shelf["shelves"].values()).items())), "files by number of shelves (10 means 10 or more)"),
            "on_no_shelf": item(many(lambda r: not r["map_rows"]), "files named by no shelf row"),
            "staging": item({"files_staged": len(shelf["staged"] & names), "rows": shelf["staged_rows"], "line_references": shelf["staged_lines"]}, "the librarian's working rows in cic/corpus-map/_staging/"),
            "records": item({"by_kind": dict(recs["by_kind"].most_common()), "by_world": dict(recs["by_world"].most_common()), "total": sum(recs["by_kind"].values()),
                             "source_record_kinds": dict(recs["source_kinds"]), "line_citations": recs["line_citations"]}, "records/<world>/<kind>/*.md, fixture world left out"),
            "files_cited_by_records": item(many(lambda r: r["records_citing"]), METHODS["records_citing"]),
            "files_with_source_record": item(many(lambda r: r["source_records"]), "files named in the edition of a source record"),
            "files_with_quote": item(many(lambda r: r["quote_records"]), "files cited by at least one quote record"),
            "files_on_tree": item(many(lambda r: r["tree_pages"]), METHODS["tree_pages"]),
            "files_used_by_either": item(many(used), "cited by a record, named by a source record, or named in the census"),
            "shelved_but_no_record": item(many(lambda r: r["map_rows"] and not r["records_citing"] and not r["source_records"]), "on a shelf; no record or source record names it"),
            "shelved_but_no_use": item(many(lambda r: r["map_rows"] and not used(r)), "on a shelf; no record and no Tree page names it"),
            "no_use_no_papers": item(many(lambda r: not used(r) and not r["working_papers"]), "no record, no Tree page and no working paper names it: nothing but the Library's own intake has touched it"),
            "no_shelf_no_use_no_papers": item(many(lambda r: not used(r) and not r["working_papers"] and not r["map_rows"]), "the same, and on no shelf"),
            "census": item({**census["counts"], "entry_kinds": dict(census["kinds"]), "file_mentions": sum(census["refs"].values()), "rows_with_file_and_lines": census["with_lines"]}, "the Church Family Tree's data"),
            "working_papers_scanned": item(papers["scanned"], "Build and Archive documents searched"),
            "broken_names": item({"records": dict(recs["broken"]), "census": dict(census["broken"]), "shelves": sorted(shelf["broken"]), "build_papers": {k: len(v) for k, v in sorted(papers["broken"].items())}}, "names of texts that are not in the Library: for records and papers, names after cic/texts/; for the census, any .txt or .xml name except a host's own _djvu.txt"),
            "identical_files": item(sum(v - 1 for v in shas.values() if v > 1), "files with the same SHA-256 as another"),
            "shared_archive_ids": item({k: sorted(Path(r["path"]).name for r in rows if r["archive_id"] == k) for k, v in ids.items() if v > 1}, "host items named by more than one file"),
            "near_duplicate_groups": item(len(multi), METHODS["overlap"]),
            "near_duplicate_files": item(sum(map(len, multi)), "files in those groups"),
            "near_duplicate_list": item(sorted(multi), "the groups"),
            "partial_overlap_pairs": item(len(partial), "pairs sharing a tenth to a half"),
            "partial_overlap_top": item([f"{s:.2f} {n} {a} | {b}" for s, n, a, b in sorted(partial, reverse=True)[:60]], "the strongest partial overlaps"),
            "files_with_decode_faults": item(many(lambda r: r["replacement_chars"]), "files with a byte sequence that is not valid UTF-8, or a stored U+FFFD"),
        },
        "seconds": round(time.time() - t0),
    }
    (args.out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(rows)} files, {summary['seconds']}s -> {args.out}")


if __name__ == "__main__":
    main()
