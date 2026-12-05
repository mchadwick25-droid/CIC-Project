"""Tests for shelf_leads.py on a small fixture built in a temporary directory.
Run: python cic/engine/tests_shelf_leads.py

Same check()/results/sys.exit() convention as the other tests_corpus_*.py
scripts in this directory. Needs no vendored text: the fixture writes its own
census, search names, corpus-map buckets and texts, and indexes them with
corpus_index.passage_units().
"""
import json
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus_index as ci
import shelf_leads as sl


def check(label, ok):
    print(f"  {'OK ' if ok else '***'} {label}")
    return ok


CENSUS = {"movements": [
    {"id": "valley-brethren", "name": "The Valley Brethren", "shortName": "Valdenses",
     "entry": {"worldName": "The Valley", "subtitle": "Valley Brethren"},
     "people": [{"name": "Peter Valdo", "author": "valdo", "held": "x"}, {"person": "henry-of-arles"}]},
    {"id": "henry-of-arles", "kind": "person", "name": "Henry of Arles", "toldWithin": "valley-brethren"},
    {"id": "mara-of-lyon", "kind": "person", "name": "Mara of Lyon", "toldWithin": "valley-brethren"},
    {"id": "city-church", "name": "The City Church",
     "people": [{"name": "Bishop Odo", "author": "odo", "held": "y"}]},
]}

SEARCH_NAMES = {"rows": [
    {"name": "Poor of Lyon", "kind": "other name", "entry": "valley-brethren"},
    {"name": "Odonians", "kind": "other name", "entry": "city-church"},
]}

BUCKETS = {
    "valley-brethren": [
        {"row_id": "a", "work": "Rule", "author": "valdo", "source_file": "valdo_rule.txt",
         "locus": "whole", "role": "tradition", "confidence": "assigned", "note": "n"},
    ],
    "city-church": [
        {"row_id": "b", "work": "Against the Valdenses", "author": "odo",
         "source_file": "odo_against.xml", "locus": "d1", "role": "tradition",
         "confidence": "assigned", "note": "n"},
    ],
}

TEXTS = {
    "valdo_rule.txt": "The Valdenses keep this rule.\nPeter Valdo wrote it.\n",
    "odo_against.xml": (
        '<ThML><body>\n<div1 title="Book One" id="i">\n<p>Of the <i>Valdenses</i>, who\n'
        'call themselves the Poor of\nLyon, and of their teacher Peter Valdo.</p>\n'
        '<p>The VALDENSES &amp; their errors.</p>\n</div1>\n'
        '<div1 title="Book Two" id="ii">\n<p>Henry of Arles was among them.</p>\n</div1>\n'
        '</body></ThML>\n'),
    "chronicle.txt": "Title: A Chronicle of Mara of Lyon\nCreator: anonymous\n\nYear one.\nThe brethren met. The valley was green.\nMara of Lyon came.\n",
    "unrelated.txt": "Nothing here names anyone.\n",
}


def build_fixture(root: Path) -> dict:
    texts = root / "texts"
    cmap = root / "corpus-map"
    texts.mkdir()
    cmap.mkdir()
    for name, body in TEXTS.items():
        (texts / name).write_text(body, encoding="utf-8")
    for cid, rows in BUCKETS.items():
        (cmap / f"{cid}.yaml").write_text(
            json.dumps({"atlas_id": cid, "works": rows}), encoding="utf-8")
    census = root / "census.json"
    census.write_text(json.dumps(CENSUS), encoding="utf-8")
    names = root / "search-names.json"
    names.write_text(json.dumps(SEARCH_NAMES), encoding="utf-8")
    db = root / "INDEX.sqlite"
    conn = sqlite3.connect(db)
    conn.execute("CREATE VIRTUAL TABLE passages USING fts5(address, file UNINDEXED, title, text, "
                 "apparatus UNINDEXED, tokenize='porter unicode61')")
    for path in sorted(texts.iterdir()):
        for u in ci.passage_units(path):
            conn.execute("INSERT INTO passages VALUES (?, ?, ?, ?, ?)",
                         (f"cic:{path.name}:{u['locus']}", path.name, u["title"], u["text"],
                          int(u["apparatus"])))
    conn.commit()
    conn.close()
    return dict(db_path=db, texts_dir=texts, map_dir=cmap, census_path=census,
                search_names_path=names)


results = []

with tempfile.TemporaryDirectory() as tmp:
    paths = build_fixture(Path(tmp))
    forms, leads = sl.find_leads("valley-brethren", **paths)
    by_file = {lead.file: lead for lead in leads}
    keys = set(forms)

    results.append(check("entry names, world name and subtitle are forms",
                         {"the valley brethren", "valdenses", "the valley", "valley brethren"} <= keys))
    results.append(check("a search-names row for the entry is a form; another entry's is not",
                         "poor of lyon" in keys and "odonians" not in keys))
    results.append(check("the name of a tradition-role author on the shelf is a form",
                         "author valdo" in forms["peter valdo"].origins))
    results.append(check("a person the entry points to and a person told within it are forms",
                         "henry of arles" in keys and "mara of lyon" in keys))
    results.append(check("a file already on the entry's shelf is never a lead",
                         "valdo_rule.txt" not in by_file))
    results.append(check("an outside witness shelved on another entry is a lead, with its shelf named",
                         "odo_against.xml" in by_file
                         and by_file["odo_against.xml"].shelved_on == ["city-church (tradition)"]))
    results.append(check("an unshelved file that names a person told within the entry is a lead",
                         "chronicle.txt" in by_file and by_file["chronicle.txt"].shelved_on == []))
    chron = by_file.get("chronicle.txt")
    results.append(check("a hit in a plain-text intake header is labelled header and shown after body hits",
                         chron is not None
                         and [(p["line"], p["locus"]) for p in chron.passages] == [(6, "line6"), (1, "header")]))
    results.append(check("a file that names nothing is not a lead", "unrelated.txt" not in by_file))

    odo = by_file["odo_against.xml"]
    results.append(check("own case and capitals both count; markup inside the text does not hide a form",
                         odo.hits.get("valdenses") == 2))
    results.append(check("a form split across a line break still matches", odo.hits.get("poor of lyon") == 1))
    results.append(check("the strongest lead ranks first", leads[0].file == "odo_against.xml"))
    first = odo.passages[0]
    results.append(check("a passage gives the file's own line number, the div id and the text",
                         first["line"] == 3 and first["locus"] == "i"
                         and first["text"] == "Of the Valdenses , who"))
    henry = [p for p in odo.passages if p["form"] == "henry of arles"]
    amp = [p for p in sl.scan_file(paths["texts_dir"] / "odo_against.xml",
                                   {"v": sl.form_pattern("Valdenses")}, 5)[1] if p["line"] == 6]
    results.append(check("entities are shown as text", amp and amp[0]["text"] == "The VALDENSES & their errors."))
    results.append(check("passages stop at the --passages limit", len(odo.passages) == 3 and not henry))

    results.append(check("lower-case 'brethren' is not 'Valley Brethren', and a capitalised form needs its own case",
                         "chronicle.txt" not in by_file or "valley brethren" not in by_file["chronicle.txt"].hits))
    _, leads_ic = sl.find_leads("valley-brethren", extra_forms=["Brethren"], ignore_case=True, **paths)
    ic = {lead.file: lead for lead in leads_ic}
    results.append(check("--form adds a form, and --ignore-case matches any case",
                         ic["chronicle.txt"].hits.get("brethren") == 1))
    forms_px, leads_px = sl.find_leads("valley-brethren", extra_forms=["Valdens*"], **paths)
    px = {lead.file: lead for lead in leads_px}
    results.append(check("a form ending in * matches any ending of its last word",
                         px["odo_against.xml"].hits.get("valdens*") == 2
                         and sl.form_pattern("Valdens*").fullmatch("Valdensium") is not None))
    forms_ex, leads_ex = sl.find_leads("valley-brethren", exclude=["mara of LYON"], **paths)
    results.append(check("--exclude drops a form case-insensitively, and its only lead with it",
                         "mara of lyon" not in forms_ex
                         and "chronicle.txt" not in {lead.file for lead in leads_ex}))
    results.append(check("per-form counts are filled from the off-shelf files only",
                         forms["valdenses"].files == 1 and forms["valdenses"].hits == 2))
    text = sl.render("valley-brethren", forms, leads, 10, False)
    results.append(check("the report names the shelf and marks unshelved files",
                         "shelved on: city-church (tradition)" in text and "shelved on: unshelved" in text))
    try:
        sl.find_leads("no-such-entry", **paths)
        results.append(check("an unknown census id is refused", False))
    except SystemExit:
        results.append(check("an unknown census id is refused", True))

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
