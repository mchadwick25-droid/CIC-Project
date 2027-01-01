import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from library_navigation import __main__ as cli  # noqa: E402
from library_navigation import marked, numerals, plain, sections, store  # noqa: E402

PROSE = "The brethren went out to the desert and stayed there for many days in prayer and in fasting.\n"


def chapter(head, title="", lines=12):
    return f"\n\n{head}\n\n" + (f"{title}\n\n" if title else "") + PROSE * lines


def refs(outline):
    return [s.ref for s in outline.sections]


@pytest.mark.parametrize("token,value", [
    ("XIV", 14), ("xiv.", 14), ("IIII", 4), ("12", 12), ("Primus", 1), ("SECVNDVS", 2), ("Erstes", 1), ("Dritter", 3),
    ("troisième", 3), ("TERCERO", 3), ("вторая", 2), ("ΙΒ΄", 12), ("twenty-first", 21), ("vigesimus", 20)])
def test_clean_numerals(token, value):
    assert numerals.readings(token)[0] == (value, 1.0)


@pytest.mark.parametrize("token,value", [("YII", 7), ("XVin", 18), ("CXXVIL", 127), ("lll", 3), ("XXHI", 23), ("ХХУП", 27), ("COLXXIX", 279)])
def test_spoiled_numerals_keep_the_printed_value_as_a_reading(token, value):
    readings = dict(numerals.readings(token))
    assert 0 < readings[value] < 1


def test_words_are_not_numerals():
    assert numerals.readings("Domini") == ()
    assert numerals.readings("8⁵") == ()


def test_chapters_nest_under_books_and_numbers_restart():
    raw = "".join(chapter(f"BOOK {b}.") + "".join(chapter(f"CHAPTER {c}.", "OF THINGS DONE") for c in ("I", "II", "III"))
                  for b in ("I", "II"))
    o = sections.build_plain(raw, ["eng"])
    assert o.grade == "strong"
    assert refs(o) == ["book1", "book1/chapter1", "book1/chapter2", "book1/chapter3",
                       "book2", "book2/chapter1", "book2/chapter2", "book2/chapter3"]
    lines = raw.split("\n")
    for s in o.sections:
        assert lines[s.start].startswith(("BOOK", "CHAPTER"))
    first, second = o.sections[0], o.sections[4]
    assert first.end < second.start and o.sections[3].end <= first.end
    assert o.sections[1].title == "CHAPTER I. / OF THINGS DONE"


def test_contents_list_is_not_the_body():
    names = ["I", "II", "III", "IV", "V", "VI"]
    toc = "CONTENTS\n\n" + "\n".join(f"CHAPTER {n}. The matter of {n} . . . {k * 20 + 3}" for k, n in enumerate(names)) + "\n"
    raw = toc + "".join(chapter(f"CHAPTER {n}") for n in names)
    o = sections.build_plain(raw, ["eng"])
    found = [s for s in o.sections if s.ref.startswith("chapter")]
    assert len(found) == 6
    assert min(s.start for s in found) > raw[:raw.index("\n\nCHAPTER I\n")].count("\n")


def test_missing_number_is_reported_and_spoiled_number_is_filled():
    raw = "".join(chapter(f"CHAPTER {n}") for n in ("I", "II", "IV", "V", "VI", "VII"))
    o = sections.build_plain(raw, ["eng"])
    assert [g[:3] for g in o.gaps] == [["chapter", 3, 3]]
    raw = "".join(chapter(f"CHAPTER {n}") for n in ("I", "II", "@#", "IV", "V", "VI", "VII"))
    o = sections.build_plain(raw, ["eng"])
    assert o.gaps == []
    assert [s.repaired for s in o.sections] == [False, False, True, False, False, False, False]


def test_page_headings_and_citations_are_rejected():
    page = "went on until the evening and\n\nCHAP. {n}. CHRISTIAN RELIGION. {p}\n\nthen they returned to the house where they were staying that night.\n"
    raw = ""
    for k, n in enumerate(("I", "II", "III", "IV", "V"), 1):
        raw += chapter(f"CHAPTER {n}.") + page.format(n=n, p=k * 10) + PROSE * 5 + page.format(n=n, p=k * 10 + 2) + PROSE * 3
        raw += "Chap. ii. ver. 14, and the rest of it as the apostle says in that place.\n"
    o = sections.build_plain(raw, ["eng"])
    assert refs(o) == [f"chapter{k}" for k in range(1, 6)]
    assert all(s.title.startswith("CHAPTER") for s in o.sections)


def test_a_file_without_headings_gets_no_sections():
    o = sections.build_plain(PROSE * 300, ["eng"])
    assert o.grade == "none" and o.sections == []


def test_two_languages_side_by_side_are_kept_apart():
    pairs = [("CAPITOLO PRIMO.", "CHAPTER FIRST."), ("CAPITOLO SECONDO.", "CHAPTER SECOND."), ("CAPITOLO TERZO.", "CHAPTER THIRD."),
             ("CAPITOLO QUARTO.", "CHAPTER FOURTH."), ("CAPITOLO QUINTO.", "CHAPTER FIFTH.")]
    o = sections.build_plain("".join(chapter(a) + chapter(b) for a, b in pairs), ["ita", "eng"])
    assert "chapter-ita5" in refs(o) and "chapter-eng5" in refs(o) and len(o.sections) == 10


def test_headings_named_in_the_contents_are_found_in_the_body():
    names = ["The Night Watches", "A Letter from Egypt", "The Bread of Tears", "On Keeping Silence", "Abba Moses Speaks",
             "The Weaver of Baskets", "A Last Farewell"]
    raw = "CONTENTS\n\n" + "\n".join(f"{n} . . . . {k * 30 + 5}" for k, n in enumerate(names)) + "\n\n"
    raw += "".join(chapter(n.upper(), lines=30) for n in names)
    o = sections.build_plain(raw, ["eng"])
    got = [s for s in o.sections if not s.apparatus]
    assert [s.title for s in got] == [n.upper() for n in names]
    assert got[0].ref == "the-night-watches"


THML = """<ThML>
<ThML.body>
<div1 title="Title Page." id="i"><p>Title</p></div1>
<div1 title="Work One" id="ii">
<p>Opening words.</p>
<div2 title="Chapter I." id="ii.i"><p>First chapter text.</p></div2>
<div2 title="Chapter II." id="ii.ii"><p>Second chapter text.</p></div2>
</div1>
</ThML.body>
</ThML>
"""


def test_thml_ids_are_kept():
    o = marked.build_marked(THML)
    assert refs(o) == ["i", "ii", "ii.i", "ii.ii"]
    assert [s.apparatus for s in o.sections] == [True, False, False, False]
    work = o.sections[1]
    assert (work.start + 1, work.level) == (4, 1)
    assert work.end >= o.sections[3].end
    assert THML.split("\n")[o.sections[2].start].startswith("<div2")


def test_styling_divs_do_not_cut_the_thml_tree():
    raw = THML.replace("<p>First chapter text.</p>", '<div class="Index"><p>First chapter text.</p></div>')
    assert refs(marked.build_marked(raw)) == ["i", "ii", "ii.i", "ii.ii"]


@pytest.fixture
def shelf(tmp_path, monkeypatch):
    texts, out = tmp_path / "texts", tmp_path / "maps"
    texts.mkdir()
    (texts / "book_one.txt").write_text("".join(chapter(f"CHAPTER {n}") for n in ("I", "II", "III", "IV", "V")))
    (texts / "vol.xml").write_text(THML)
    monkeypatch.setattr(store, "TEXTS", texts)
    monkeypatch.setattr(store.texts, "__defaults__", (texts,))
    return texts, out


def test_command_line_builds_only_what_changed(shelf, capsys):
    texts, out = shelf
    assert cli.main(["--out", str(out), "build", "--jobs", "1"]) == 0
    assert "2 texts" in capsys.readouterr().out
    cli.main(["--out", str(out), "build", "--jobs", "1"])
    assert "kept 2" in capsys.readouterr().out
    (texts / "book_one.txt").write_text((texts / "book_one.txt").read_text() + chapter("CHAPTER VI"))
    cli.main(["--out", str(out), "build", "--jobs", "1"])
    assert "kept 1" in capsys.readouterr().out
    record = store.load("book_one.txt", out)
    assert len(record["sections"]) == 6 and record["grade"] == "strong"
    assert json.loads((out / "book_one.txt.json").read_text())["fields"] == store.FIELDS


def test_find_gives_the_enclosing_section(shelf, capsys):
    _, out = shelf
    cli.main(["--out", str(out), "build", "--jobs", "1"])
    capsys.readouterr()
    third = store.load("book_one.txt", out)["sections"][2]
    assert cli.main(["--out", str(out), "find", "book_one.txt", str(third["start_line"] + 4)]) == 0
    assert "cic:book_one.txt:chapter3" in capsys.readouterr().out
    assert cli.main(["--out", str(out), "find", "vol.xml", "6"]) == 0
    assert "cic:vol.xml:ii.i" in capsys.readouterr().out


def test_hash_finds_a_section_again_after_lines_move():
    raw = "".join(chapter(f"CHAPTER {n}") for n in ("I", "II", "III", "IV", "V"))
    before = [s.sha1 for s in sections.build_plain(raw, ["eng"]).sections]
    after = [s.sha1 for s in sections.build_plain("\n\n\n" + raw, ["eng"]).sections]
    assert before == after
