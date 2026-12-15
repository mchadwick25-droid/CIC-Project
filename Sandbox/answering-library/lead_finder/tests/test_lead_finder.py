import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest  # noqa: E402

from index.contract import Passage  # noqa: E402
from lead_finder import leads, resolve, topic, verify  # noqa: E402


def _leads(text, style="arabic"):
    return leads.find_leads(text.split("\n"), 1, len(text.split("\n")), "s", "f", "x", style)


def test_benson_letter_and_sections():
    (lead,) = _leads("cf. Ep. 55. 3, 4 for this")
    assert lead.work == "epistulae" and lead.numbers == [[55, 3, 4]] and lead.status == "read"


def test_benson_plural_letters_and_ocr_repair():
    (lead,) = _leads("see Epp. 55, 59")
    assert lead.numbers == [[55], [59]]
    (lead,) = _leads("Ep. 17. i 'ex")
    assert lead.numbers == [[17, 1]] and lead.ocr_repaired


def test_duchesne_roman_letters():
    (a,) = _leads("Ep. LV, 8.", "roman")
    assert a.numbers == [[55, 8]]
    (b,) = _leads("Ep. XLV, XLVIII.", "roman")
    assert b.numbers == [[45], [48]]
    (c,) = _leads("Ep. 5, 6, 10-12.", "roman")
    assert c.numbers == [[5], [6], [10], [11], [12]]


def test_other_author_letter_is_not_cyprian():
    found = _leads("Aug. Ep. 98. 5")
    assert found[0].work.startswith("other:")


def test_treatise_and_bare_chapter_inherits_named_work():
    found = _leads("De Lapsis, c. 17.\nand c. 3, cf. c. 10.")
    assert found[0].work == "de_lapsis" and found[0].numbers == [[17]]
    inherited = [l for l in found if l.inherited_work]
    assert {tuple(l.numbers[0]) for l in inherited} == {(3,), (10,)}
    assert all(l.work == "de_lapsis" for l in inherited)


def test_unreadable_number_is_kept_not_guessed():
    (lead,) = _leads("Ep. ^8. 10). The history")
    assert lead.status == "unreadable" and lead.numbers == []


def test_topic_selection_rule():
    lines = ["grace sin penance baptism forgiveness " * 4] + ["the city walls and the harbour " * 8] * 3
    scores = topic.score_sections(lines, [("a", "", 1, 1), ("b", "", 2, 2), ("c", "", 3, 3), ("d", "", 4, 4)])
    assert scores[0].chosen and not any(s.chosen for s in scores[1:])


def _p(pid, file, locus, start, text="x"):
    return Passage(pid, file, locus, "", 1, text, 1, "lat", "Latn", False, "known", None, None, start, start + 10)


def test_resolve_letter_section_and_whole(monkeypatch):
    f = resolve.WORKS["epistulae"].file
    ps = (_p("a", f, "letter55.section3", 0), _p("b", f, "letter55.section4", 20), _p("n", f, "letter55.section3/notes", 40))
    monkeypatch.setattr(resolve, "file_passages", lambda out, file: ps if file == f else ())
    r = resolve.resolve_group("epistulae", [55, 3], Path("."), frozenset({f}))
    assert r.status == "resolved" and r.targets[0].passage_ids == ("a",)
    whole = resolve.resolve_group("epistulae", [55], Path("."), frozenset({f}))
    assert whole.targets[0].scope == "whole" and whole.targets[0].passage_ids == ("a", "b")
    assert resolve.resolve_group("epistulae", [55, 9], Path("."), frozenset({f})).status == "no_division"
    assert resolve.resolve_group("epistulae", [55, 3], Path("."), frozenset()).status == "off_shelf"


def test_wrong_work_guard_in_multi_work_volume():
    f = resolve.ANF05
    assert resolve.same_work("pontius_vita", _p("x", f, "iv.iii/line26571", 0))
    assert not resolve.same_work("pontius_vita", _p("y", f, "iii.iv.i.ii.iii", 0))
    assert not resolve.same_work("de_lapsis", _p("z", f, "iv.iii/line1", 0))


def test_verify_validate_refuses_gaps_and_unknowns():
    manifest = [{"target": "t1", "leads": ["l1"], "scope": "section", "loci": ["letter1.section1"]}]
    good = {"targets": [{"target": "t1", "leads": [{"lead_id": "l1", "holds": "yes"}], "sections": [], "bears_on": ["C4.S1"]}]}
    assert verify.validate(manifest, good, {"C4.S1"}) == []
    assert verify.validate(manifest, {"targets": []}, {"C4.S1"})
    bad = json.loads(json.dumps(good))
    bad["targets"][0]["leads"][0]["holds"] = "maybe"
    bad["targets"][0]["bears_on"] = ["C9.S1"]
    assert len(verify.validate(manifest, bad, {"C4.S1"})) == 2
