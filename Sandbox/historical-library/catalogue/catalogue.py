"""One catalogue entry for every file in the Library.

python catalogue/catalogue.py sheets  --db FULL.db --inventory files.csv --home DIR [--part 0 --parts 4]
python catalogue/catalogue.py collect --db FULL.db --inventory files.csv --home DIR --out entries.jsonl

`sheets` writes sheets/<file number>.txt: what the file says about itself, its opening, its headings, and passages
from across it. Half the passages are evenly spread. The others are chosen for first-hand and overlooked lives.
A model follows entry.md and writes out/<file number>.json. `collect` checks each reply, turns its passage numbers
into exact addresses, and copies the words from the source file. A model's reply never supplies a source's words.
"""
import argparse
import csv
import json
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from hl.ingest import clean, split_header  # noqa: E402
from hl.store import TEXTS  # noqa: E402

LENSES = {name: re.compile(rf"\b(?:{words})", re.I) for name, words in {
    "first-hand": r"I saw|I was|I went|my (?:mother|father|wife|husband|child|son|daughter|brother|sister)|vidi\b|mihi dixit|ego ipse|"
                  r"j'ai vu|j'étais|ma (?:mère|femme)|ich (?:sah|war|kam)|mein(?:e|er)? (?:mutter|frau|vater)|yo vi|mi (?:madre|mujer)|"
                  r"io vidi|mia madre|eu vi|minha mãe|я (?:был|видел)|моя мать|ik zag|mijn (?:moeder|vrouw)",
    "women": r"wom[ae]n|widow|midwi|maiden|sister|muli|femin|vidua|virgin|femme|veuve|fille|frau|weib|witwe|mujer|viuda|donn[ae]\b|"
             r"vedov|mulher|женщ|вдов|жен[аыуе]\b|γυν|χήρ|vrouw|weduw",
    "children": r"child|infant|orphan|school-?(?:boy|girl)|puer|infan|orphan|pupill|enfant|orphelin|kind(?:er)?\b|waise|niñ|huérfan|fanciull|"
                r"orfan|criança|дет(?:и|ей|ям)|сирот|παιδ|ὀρφαν|kinderen",
    "enslaved and poor": r"slave|negro|bondm|beggar|hungry|famine|poverty|serv(?:us|i|orum)\b|ancill|pauper|mendic|esclav|pauvre|famin|"
                         r"sklav|arm(?:e|en|er)\b|hunger|pobre|hambre|schiav|pover|escrav|раб(?:ы|ов|а)\b|нищ|голод|δοῦλ|πτωχ|slaaf|slaven",
    "sickness and death": r"plague|pestilen|fever|dying|deathbed|buried|aegrot|morb|peste|sepult|moribund|maladie|mourant|enterr|krank|"
                          r"sterbe|begr[aä]b|enferm|muerte|malat|morte|болезн|умер|чум|νόσ|θάνατ|ziek|sterf",
    "prison and suffering": r"prison|gaol|dungeon|tortur|fetter|carcer|vincul|torment|cachot|gef[aä]ngni|kerker|folter|c[aá]rcel|prisi[oó]n|"
                            r"prigion|темниц|тюрьм|мучен|φυλακ|δεσμ|βασαν|gevang",
    "prayer and song": r"prayed|hymn|sang|singing|wept|orav|cantav|lacrim|pri[èe]re|chant|larme|gebet|gesang|tr[aä]nen|oraci[oó]n|cant(?:ar|o)|"
                       r"preghier|lagrim|oraç|молит|пени|слез|προσευχ|ὕμν|δάκρυ|gebed|zong",
    "doubt and dissent": r"doubt|despair|heretic|refused|confess(?:ed|ion)|murmur|dubit|desperat|haeretic|hæretic|recus|doute|désespoir|hérétiq|"
                         r"zweifel|ketzer|verzweif|duda|hereje|dubbio|eretic|dúvida|сомнен|ерети|αἱρε|ἀπιστ|twijfel|ketter",
    "strangers": r"jew|turk|moor|heathen|indian|pagan|saracen|mahomet|judae|gentil|infidel|juif|turc|sauvage|païen|juden|heiden|t[uü]rken|"
                 r"jud[ií]o|moro|indio|gentio|ebre[io]|turch|евре|татар|язычн|ἰουδαῖ|ἔθν|heiden",
    "work and daily life": r"plough|harvest|weav|shoemaker|servant|market|kitchen|supper|farmer|agricol|messis|textor|laboureur|moisson|artisan|"
                           r"bauer|handwerk|ernte|labrador|cosecha|contadin|lavrador|крестьян|ремесл|хлеб|ἐργ|γεωργ|boer|ambacht",
}.items()}
JUNK = re.compile(r"[^\w\s.,;:'\"()\-—–’‘“”!?«»¿¡·]")
NUMBERS = re.compile(r"\d")
ENUMS = json.loads((HERE / "terms.json").read_text())


def online(row: dict) -> str:
    """Where a reader can see the scan: the stated page, or the Internet Archive item. A licence page is not a source."""
    if row["source_url"] and "creativecommons.org" not in row["source_url"]:
        return row["source_url"]
    return f"https://archive.org/details/{row['archive_id']}" if re.fullmatch(r"[\w.-]+", row["archive_id"]) else ""


ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["sheets", "collect"])
ap.add_argument("--db", type=Path, required=True)
ap.add_argument("--inventory", type=Path, required=True)
ap.add_argument("--home", type=Path, required=True)
ap.add_argument("--out", type=Path)
ap.add_argument("--only", nargs="*", help="file names")
ap.add_argument("--part", type=int, default=0)
ap.add_argument("--parts", type=int, default=1)
a = ap.parse_args()
con = sqlite3.connect(a.db)
inventory = {Path(r["path"]).name: r for r in csv.DictReader(a.inventory.open())}
files = con.execute("SELECT fid,name,format FROM files ORDER BY fid").fetchall()
if a.only:
    files = [f for f in files if f[1] in a.only]


def rough(text: str) -> float:
    """Share of a passage that is digits or stray marks: lists, indexes and bad scans score high."""
    return (len(JUNK.findall(text)) + 2 * len(NUMBERS.findall(text))) / max(len(text), 1)


def header(raw: str, name: str) -> dict:
    """What the file says about itself, without cutting the whole file into passages."""
    if name.endswith(".xml"):
        found = re.findall(r"<DC\.(\w+)[^>]*>(.*?)</DC\.\1>", raw[:60000], re.S)
        return {k.lower(): clean(v, True) for k, v in reversed(found)}
    return split_header(raw)[0]


class Texts(dict):
    """Passage words by number, cut from the file only when asked for."""

    def __init__(self, raw: str, rows: list, markup: bool):
        self.raw, self.at, self.markup = raw, {p: (s, e) for p, s, e, _ in rows}, markup

    def __missing__(self, pid: int) -> str:
        s, e = self.at[pid]
        self[pid] = clean(self.raw[s:e], self.markup)
        return self[pid]


def choose(rows: list, texts: Texts) -> list[tuple[int, str]]:
    n = len(rows)
    spread = min(n, 6 if n < 200 else 9 if n < 1500 else 12)
    picked = {}
    for k in range(spread):
        block = rows[k * n // spread:(k + 1) * n // spread]
        middle = block[len(block) // 2 - 2:len(block) // 2 + 3] or block
        picked[min(middle, key=lambda r: rough(texts[r[0]]))[0]] = "spread"
    for name, lens in LENSES.items():
        best, score = None, 1.9
        for pid, *_ in rows[::-(-n // 400)]:
            t = texts[pid]
            if pid in picked or len(t) < 300:
                continue
            hits = {m.lower() for m in lens.findall(t)}
            s = len(hits) + .3 * len(LENSES["first-hand"].findall(t)) - 25 * rough(t)
            if s > score:
                best, score = pid, s
        if best:
            picked[best] = name
    return sorted(picked.items())


def headings(rows: list) -> list[str]:
    seen, out = set(), []
    for _, _, _, path in rows:
        h = re.sub(r"\s+", " ", path).strip()[-140:]
        key = re.sub(r"[\W\d]", "", h).lower()
        if len(key) > 3 and key not in seen and rough(h) < .2:
            seen.add(key)
            out.append(h)
    step = max(1, len(out) / 70)
    return [out[int(i * step)] for i in range(min(70, len(out)))]


def sheet(fid: int, name: str, fmt: str) -> str:
    raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
    rows = con.execute('SELECT pid,start,"end",path FROM passages WHERE fid=? ORDER BY pid', (fid,)).fetchall()
    texts = Texts(raw, rows, fmt != "plain")
    inv = inventory[name]
    facts = {k: inv[k] for k in ("title", "creator", "translator_editor", "pub_year", "languages", "language_detected", "words", "ocr_band",
                                 "ocr_note", "script_lost", "shelves") if inv.get(k)}
    meta = {k: v for k, v in header(raw, name).items() if k not in ("rights", "title", "language")}
    lines = [f"FILE {name}", "KNOWN FACTS " + json.dumps(facts, ensure_ascii=False)[:1500],
             "WHAT THE FILE'S HEADER SAYS " + json.dumps(meta, ensure_ascii=False)[:5000], "", "OPENING"]
    lines.append(" ".join(texts[r[0]] for r in rows[:8])[:3500])
    lines += ["", "HEADINGS, IN ORDER"] + headings(rows) + ["", "PASSAGES, IN ORDER"]
    picked = choose(rows, texts) if rows else []
    keys, by = {}, {r[0]: r for r in rows}
    for n, (pid, why) in enumerate(picked, 1):
        _, s, e, path = by[pid]
        keys[n] = [s, e]
        lines.append(f"[{n}] ({round(100 * s / len(raw))}% through; {path[-90:]}) {texts[pid][:1100]}\n")
    (a.home / "keys" / f"{fid}.json").write_text(json.dumps({"name": name, "passages": keys}))
    return "\n".join(lines)


def problems(d: dict, keys: dict) -> list[str]:
    bad = [f"no {k}" for k in ("title", "summary", "kind", "era", "region", "tradition", "voice", "scan") if not d.get(k)]
    for k, allowed in ENUMS.items():
        v = d.get(k) or []
        bad += [f"{k}: {x}" for x in (v if isinstance(v, list) else [v]) if x not in allowed]
    bad += [f"passage {f.get('n')}" for f in d.get("finds", []) if str(f.get("n")) not in keys]
    return bad


if a.cmd == "sheets":
    for d in ("sheets", "keys", "out"):
        (a.home / d).mkdir(parents=True, exist_ok=True)
    for fid, name, fmt in files[a.part::a.parts]:
        (a.home / "sheets" / f"{fid}.txt").write_text(sheet(fid, name, fmt))
else:
    good, wrong = [], {}
    for fid, name, fmt in files:
        f = a.home / "out" / f"{fid}.json"
        try:
            d, keys = json.loads(f.read_text()), json.loads((a.home / "keys" / f"{fid}.json").read_text())["passages"]
        except (OSError, ValueError) as x:
            wrong[fid] = [type(x).__name__]
            continue
        if bad := problems(d, keys):
            wrong[fid] = bad
            continue
        raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
        for x in d.get("finds", []):
            s, e = keys[str(x.pop("n"))]
            x |= {"address": f"{Path(name).stem}:{s}-{e}", "text": clean(raw[s:e], fmt != "plain")}
        inv = inventory[name]
        good.append({"id": Path(name).stem, "file": name, "sha256": inv["sha256"], "words": int(inv["words"] or 0), "languages": inv["languages"],
                     "source_url": online(inv), "rights": " ".join(header(raw, name).get("rights", "").split()) or inv["rights_stated"], "used_in_records": int(inv["records_citing"] or 0), **d})
    if a.out:
        a.out.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in good))
    (a.home / "wrong.json").write_text(json.dumps(wrong))
    print(f"{len(good)} entries, {len(wrong)} to write again")
    print(dict(list(wrong.items())[:12]))
