"""Tests for source_usage.py on a small fixture built in a temporary directory.
Run: python cic/engine/tests_source_usage.py
     python cic/engine/tests_source_usage.py --live    also compare the lookup with
                                                       a plain search of the live files

Same check()/results/sys.exit() convention as the other tests_*.py scripts in
this directory. The live comparison shows whether a field that names a text is
missed; it is run by hand, so the content of a page or record never fails it for
somebody else.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import source_usage as su

results = []


def check(label, ok):
    print(f"  {'OK ' if ok else '***'} {label}")
    results.append(bool(ok))


ODO, ODO_LATIN, MARA, SPARE = "odo_letters_smith1900.txt", "odo_epistulae-lat_1880.txt", "mara_life_1910.xml", "spare_book_1901.txt"

CENSUS = {
    "movements": [
        {"id": "valley-brethren", "name": "The Valley Brethren", "sources": [
            {"work": "Odo, Letters", "type": "primary"},
            {"work": "A parish site", "type": "reference", "url": "https://example.org/x"}],
         "people": [{"name": "Odo", "author": "odo", "held": "odo--letters"}],
         "modernWorks": [{"title": "A Modern History", "author": "A. Scholar"}],
         "documentedStories": [
             {"title": "The Bridge", "sources": [{"work": "Life of Mara", "type": "primary"}]},
             {"title": "The Mill", "sources": [{"work": "Life of Mara", "type": "primary", "file": f"cic/texts/{MARA}", "lines": "5-9"}]}]},
        {"id": "mara-of-lyon", "kind": "person", "name": "Mara of Lyon", "card": {
            "sources": {"about": [{"title": "Life", "file": f"cic/texts/{MARA}"},
                                  {"title": "Two prints", "file": f"cic/texts/{MARA}", "originalFile": "cic/texts/lost_1700.txt"}]},
            "quotationOriginals": [{"work": "Letters", "file": f"cic/texts/{ODO}", "lines": "3-4",
                                    "originalFile": f"cic/texts/{ODO_LATIN}", "originalLines": "30-31",
                                    "uncertain": f"The reading differs in {SPARE}, lines 7-8."}],
            "timeline": [{"when": "1170", "lines": [
                {"when": "1170", "text": "x", "reference": f"Life 1, cic/texts/{MARA} lines 10-12, 20-21"},
                {"when": "1171", "text": "x", "reference": "Life 2"},
                {"when": "1172", "text": "x", "reference": "Life 3, cic/texts/gone_1800.txt lines 1-2"},
                {"when": "1173", "text": "x", "reference": f"Odo 4, cic/texts/{ODO} lines 40-41; Life 4, cic/texts/gone_1801.txt lines 1-2",
                 "note": "See also cic/texts/gone_1802.txt."}]}]}},
    ],
    "edges": [{"id": "a--b", "from": "valley-brethren", "to": "mara-of-lyon", "sources": [
        {"kind": "primary", "work": "Letters", "file": None, "source_id": "val.source.odo"},
        {"kind": "primary", "work": "Letters", "file": f"cic/texts/{ODO}", "lines": "8", "source_id": "val.source.vanished"}]}],
}

SOURCES = {
    "val.source.odo": ("vendored", f"Smith 1900, vendored as cic/texts/{ODO}"),
    "val.source.two": ("vendored", f"cic/texts/{ODO} and cic/texts/{ODO_LATIN}"),
    "val.source.lost": ("unvendored", f"No edition held; named only in {SPARE}"),
}
ROWS = [("val.source.odo", f"Letter 1; cic/texts/{ODO}, lines 11-12"), ("val.source.odo", "Letter 2"),
        ("val.source.two", "Letter 3"), ("val.source.lost", "all"), ("val.quote.one", "used directly"),
        ("val.source.nowhere", "x"), ("val.search.log", "nothing found"),
        ("val.source.odo", f"cic/texts/{ODO}, lines 50-51; cic/texts/gone_1803.txt, line 9")]


def record(rid, rtype, extra):
    return f"---\nid: {rid}\nrecord_type: {rtype}\n{extra}---\nbody\n"


def build(root: Path) -> None:
    for name in (ODO, ODO_LATIN, MARA, SPARE):
        path = root / "cic/texts" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"Title: {name}\nRights: Public Domain\n", encoding="utf-8")
    files = {
        "cic-website/data/world-census.json": json.dumps(CENSUS),
        "records/worlds/val.yaml": "kind: formation\ndisplay_name: The Valley\ncensus_id: valley-brethren\n",
        "records/worlds/fix.yaml": "kind: fixture\ncensus_id: none\n",
        "records/val/quote/val.quote.one.md": record("val.quote.one", "quote", ""),
        "records/val/story/val.story.a.md": record(
            "val.story.a", "story", "sources:\n" + "".join(f"- source_id: {s}\n  locus: {json.dumps(l)}\n" for s, l in ROWS)),
        "records/val/honest_limit/val.limit.a.md": record("val.limit.a", "honest_limit", f"sources:\n- source_id: val.source.odo\n  locus: silent on it, cic/texts/{ODO_LATIN}, line 1\n"),
        "records/val/voice_craft/val.craft.a.md": record("val.craft.a", "voice_craft", f"sources:\n- source_id: val.source.odo\n  locus: his turns of phrase\n"),
        "Build/worlds/val/build/records/search_record/val.search.log.md": record("val.search.log", "search_record", ""),
        "cic/corpus-map/valley-brethren.yaml": f"works:\n- row_id: odo--letters\n  work: Letters of Odo\n  author: odo\n  role: tradition\n  source_file: {ODO}\n",
        "Build/Ministry/Batch/mara-of-lyon/Source_Sheet.md": f"read {SPARE}\n",
        "Build/Ministry/Sweep/all.md": f"{SPARE}\n",
    }
    for sid, (kind, edition) in SOURCES.items():
        files[f"records/val/source/{sid}.md"] = record(sid, "source", f"kind: {kind}\nedition: {json.dumps(edition)}\n")
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)


with tempfile.TemporaryDirectory() as tmp:
    build(Path(tmp))
    u = su.Usage(Path(tmp))

    print("record rows")
    story = [r for r in u.record_rows if r.owner.id == "val.story.a"]
    got = [(r.status, r.file, r.lines) for r in story]
    check("a file named in the row is known, with its lines", got[0] == (su.LIBRARY, ODO, "11-12"))
    check("a source record with one text is known", got[1] == (su.LIBRARY, ODO, ""))
    check("a source record with two texts is known in part", got[2:4] == [(su.PART, ODO_LATIN, ""), (su.PART, ODO, "")]
          or {g[:2] for g in got[2:4]} == {(su.PART, ODO), (su.PART, ODO_LATIN)})
    check("an edition we don't hold is never matched to a file its record mentions", got[4][:2] == (su.NOT_HELD, None))
    check("another record is not followed as a use", got[5][0] == su.RECORD)
    check("an id nobody has is broken", got[6][0] == su.BROKEN)
    check("an id kept with a world's searches is not broken", got[7][0] == su.RECORD)
    first = story[1]
    path, line = first.where.split(" ")[0].rsplit(":", 1)
    check("the place given is the line the row opens on",
          (Path(tmp) / path).read_text().splitlines()[int(line) - 1] == "- source_id: val.source.odo" and first.where.endswith("sources[1]"))
    check("a mention outside the sources is a note, not a use", u.record_notes[SPARE] == ["val.source.lost"])

    print("missing references")
    check("a record row reports a missing file beside a valid one",
          got[8] == (su.LIBRARY, ODO, "50-51") and got[9][:2] == (su.BROKEN, "gone_1803.txt"))

    def tree(status, name):
        return [r for r in u.tree_rows if r.status == status and r.file == name]
    check("a page row reports a missing file beside a valid one",
          len(tree(su.BROKEN, "gone_1801.txt")) == 1 and any(r.lines == "40-41" for r in tree(su.LIBRARY, ODO)))
    check("a missing file in a note is reported", tree(su.BROKEN, "gone_1802.txt")[0].where.endswith(".note"))
    check("a missing original is reported beside a valid file", len(tree(su.BROKEN, "lost_1700.txt")) == 1)
    check("a missing record is reported beside a valid file",
          [r.via for r in u.tree_rows if r.status == su.BROKEN and r.owner.kind == "link"] == ["val.source.vanished"]
          and any(r.lines == "8" and r.owner.kind == "link" for r in tree(su.LIBRARY, ODO)))
    check("the page's own answer lists what is missing", "gone_1801.txt" in su.show(u, "mara-of-lyon").split("BROKEN")[1])
    check("--list broken gives them all", all(n in su.show_list(u, "broken") for n in
                                              ("gone_1800.txt", "gone_1801.txt", "gone_1802.txt", "gone_1803.txt", "lost_1700.txt", "val.source.vanished")))

    print("what a text is there for")

    def basis(owner, name, label=""):
        return {r.basis for r in u.rows if r.owner.name == owner and r.file == name and r.status == su.LIBRARY and label in r.label}
    check("a timeline line is evidence", basis("Mara of Lyon", MARA, "timeline") == {su.EVIDENCE})
    check("a quotation is evidence", basis("Mara of Lyon", ODO, "quotation") == {su.EVIDENCE})
    check("a story's source with its lines is evidence", basis("The Mill", MARA) == {su.EVIDENCE})
    check("a page's reading list is only listed", basis("Mara of Lyon", MARA, "listed") == {su.LISTED})
    check("a voice joined by its shelf row is only a shelf link", basis("The Valley Brethren", ODO) == {su.SHELF})
    check("a note beside a claim is unclassified", basis("Mara of Lyon", SPARE) == {su.UNCLASSIFIED})
    check("a record's source row is evidence", basis("val.story.a", ODO) == {su.EVIDENCE})
    check("a record of what the sources don't say is unclassified", basis("val.limit.a", ODO_LATIN) == {su.UNCLASSIFIED})
    check("a record that shapes a voice is a mention", basis("val.craft.a", ODO) == {su.MENTION})

    print("tree rows")
    rows = {(r.owner.name, r.status, r.file, r.lines) for r in u.tree_rows}
    check("a title in words stays unknown even when the shelf holds that work", ("The Valley Brethren", su.UNKNOWN, None, "") in rows)
    check("a web address is an online source", any(r[1] == su.ONLINE for r in rows))
    check("a named voice counts through its shelf row", ("The Valley Brethren", su.LIBRARY, ODO, "") in rows)
    check("modern books for further reading are not counted", not any("Modern" in r.words for r in u.tree_rows))
    check("a story that names a file is known", ("The Mill", su.LIBRARY, MARA, "5-9") in rows)
    check("a story that names no file is unknown", ("The Bridge", su.UNKNOWN, None, "") in rows)
    check("a quotation counts its original too", ("Mara of Lyon", su.LIBRARY, ODO_LATIN, "30-31") in rows)
    check("a file named in a row's note is found", ("Mara of Lyon", su.LIBRARY, SPARE, "7-8") in rows)
    check("every line range is kept", ("Mara of Lyon", su.LIBRARY, MARA, "10-12, 20-21") in rows)
    check("a path to a missing text is broken", ("Mara of Lyon", su.BROKEN, "gone_1800.txt", "") in rows)
    check("a link with no file is known through its source record", any(r[1:3] == (su.LIBRARY, ODO) and " to " in r[0] for r in rows))

    print("working papers")
    check("a paper in a page's folder is tied to the page", u.papers(text=SPARE)[SPARE]["mara-of-lyon"])
    check("a paper tied to no page is kept apart", u.papers(text=SPARE)[SPARE][""] == {"Build/Ministry/Sweep/all.md"})
    check("asking for one page gives only its papers", set(u.papers(page="mara-of-lyon")[SPARE]) == {"mara-of-lyon"})

    print("asking")
    check("a file name", u.find(ODO) == {"text": [ODO]} and u.find("cic/texts/" + ODO[:-4]) == {"text": [ODO]})
    check("words of a title", u.find("letters of odo") == {"text": [ODO]})
    check("a page address", u.find("https://www.churchfamilytree.com/tree/mara-of-lyon.html") == {"entry": ["mara-of-lyon"]})
    check("a story title", [o.name for o in u.find("the bridge")["story"]] == ["The Bridge"])
    check("no match says so", "matches" in su.show(u, "zzz"))
    text = su.show(u, ODO)
    check("a text's answer names its record and page", "val.story.a" in text and "Mara of Lyon" in text and "own voice of The Valley Brethren" in text)
    page = su.show(u, "mara-of-lyon")
    check("a page's answer keeps known and unknown apart", page.index("KNOWN SOURCES") < page.index("NOT KNOWN") and "Life 2" in page.split("NOT KNOWN")[1])
    t = su.tally(u)
    check("every text is counted once", sum(map(len, t["groups"].values())) == t["texts"] == 4)
    check("a text with evidence and a list counts as evidence", MARA in t["groups"][su.EVIDENCE] and SPARE in t["groups"][su.UNCLASSIFIED])
    answer = su.show(u, ODO)
    check("a text's answer keeps evidence apart from a shelf link",
          answer.index("EVIDENCE FOR A CLAIM") < answer.index("val.story.a") < answer.index("SHELF LINK ONLY") < answer.index("[valley-brethren.html]"))

if "--live" in sys.argv[1:]:
    print("live files")
    live = su.Usage()
    word = re.compile(r"[\w.\-]+")

    def names(text):
        return {w.rstrip(".") for w in word.findall(text)} & live.texts

    answered = {}
    for r in live.tree_rows:
        if r.status == su.LIBRARY and not (r.where.endswith(".held")):
            answered.setdefault(r.owner, set()).add(r.file)
    wrong = [o.id for o, data, _ in live.owners if names(json.dumps(data, ensure_ascii=False)) != answered.get(o, set())]
    check(f"every text named in the census is in the lookup, owner by owner ({len(live.owners):,} owners)", not wrong)
    if wrong:
        print("     ", wrong[:10])
    cited = {}
    for r in live.record_rows:
        if r.status == su.LIBRARY and not r.via:
            cited.setdefault(r.owner.id, set()).add(r.file)
    wrong = [i for i, rec in live.records.items() if rec.get("record_type") != "source"
             and names(json.dumps(rec.get("sources") or [], ensure_ascii=False)) != cited.get(i, set())]
    check(f"every text named in a record's sources is in the lookup ({len(live.records):,} records)", not wrong)
    if wrong:
        print("     ", wrong[:10])

print(f"\n{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
