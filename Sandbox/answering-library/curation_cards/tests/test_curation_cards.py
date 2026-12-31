import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest  # noqa: E402

from cic.engine.passage_finding.contract import Passage  # noqa: E402
from cic.engine.passage_finding.signposts import leads, resolve  # noqa: E402
from curation_cards import cardcheck, cards, claimcheck, topic, verify  # noqa: E402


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


PASSAGE = "Cyprianus Cornelio fratri. lapsi qui Cartaginem paenitentiam agunt ad ecclesiam redire possunt"
GIVEN = {"header": "Epistulae. section 3", "opening": "CYPRIANVS CORNELIO FRATRI S.", "before": "", "passage": PASSAGE,
         "after": ""}


def _card(**over):
    card = {"passage_id": "p", "speaker": {"name": "Cyprian", "anchor": "Cyprianus Cornelio"},
            "claims": [{"text": "The lapsed who do penance in Carthage may come back to the church.",
                        "anchor": "paenitentiam agunt ad ecclesiam redire"}],
            "doing": {"mode": "ruling", "toward": "the return of the lapsed", "anchor": "redire possunt"},
            "not_for": ["It does not say how long the penance lasts."],
            "questions": ["Could someone who denied the faith come back?", "Is there a second chance after falling away?",
                          "Can I be forgiven?", "Did they let people back into church?"],
            "plain_words": ["forgiven", "second chance", "come back", "repent", "church"],
            "perspective": [], "left_out": []}
    card.update(over)
    return card


def _check(card, given=GIVEN):
    return cardcheck.check_card(card, given, "", set(), 430)


def test_card_check_passes_an_anchored_card():
    r = _check(_card())
    assert r.status == "ok", r.reasons


def test_card_check_flags_an_anchor_not_in_the_passage():
    bad = _card(claims=[{"text": "He forgives them.", "anchor": "ego remitto peccata"}])
    assert "claims[0]:anchor_not_in_passage" in _check(bad).reasons


def test_card_check_flags_added_name_and_number():
    r = _check(_card(claims=[{"text": "Three hundred fell in Rome under Decius.", "anchor": "lapsi qui"}]))
    assert r.status == "flagged"
    assert any("Rome" in x for x in r.reasons) and any("Decius" in x for x in r.reasons)
    assert any("Three" in x or "hundred" in x for x in r.reasons)


def test_card_check_horizon():
    r = _check(_card(not_for=["Not a rule for churches today."]))
    assert any("present_day:today" in x for x in r.reasons)
    r = _check(_card(claims=[{"text": "The council met in 451.", "anchor": "lapsi qui"}]))
    assert any("after_window:451" in x for x in r.reasons)
    for phrase in ("a chronicler three centuries later copied it out", "the way a modern wedding requires an officiant",
                   "This reads differently today", "the practice would later become penance"):
        r = _check(_card(not_for=[phrase]))
        assert any("present_day" in x for x in r.reasons), phrase


def test_card_check_spelling_variants_and_idioms():
    given = dict(GIVEN, opening="CVPRIANO MOVSES ET MAXIMVS")
    card = _card(speaker={"name": "Moyses and Maximus", "anchor": "MOVSES ET MAXIMVS"},
                 claims=[{"text": "They write in the first person to Cyprian.", "anchor": "lapsi qui"}])
    assert _check(card, given).status == "ok", _check(card, given).reasons


def test_card_check_form_counts():
    few = _check(_card(questions=["Only one?"]))
    assert few.status == "form" and any(x.startswith("questions_count") for x in few.reasons)


def test_claim_pruning_deletes_unsupported_items():
    card = _card(claims=[{"text": "a", "anchor": "x"}, {"text": "b", "anchor": "y"}], not_for=["n1", "n2"])
    final = claimcheck.prune(card, {"claims[0]": "unsupported", "claims[1]": "supported", "speaker": "unsupported",
                                    "not_for[1]": "unsupported"})
    assert [c["text"] for c in final["claims"]] == ["b"] and final["speaker"]["name"] == "" and final["not_for"] == ["n1"]


def test_claimcheck_validate():
    manifest = [{"passage_id": "p", "items": ["speaker", "claims[0]"]}]
    good = {"cards": [{"passage_id": "p", "items": [{"item": "speaker", "verdict": "supported"},
                                                    {"item": "claims[0]", "verdict": "unsupported", "beyond": "x"}]}]}
    assert claimcheck.validate(manifest, good) == []
    assert claimcheck.validate(manifest, {"cards": []})


def test_edition_title_carries_no_project_fact():
    assert resolve.edition_title("sententiae") == "Sententiae Episcoporum"
    assert "256" not in resolve.WORKS["sententiae"].title


def test_verify_validate_refuses_gaps_and_unknowns():
    manifest = [{"target": "t1", "leads": ["l1"], "scope": "section", "loci": ["letter1.section1"]}]
    good = {"targets": [{"target": "t1", "leads": [{"lead_id": "l1", "holds": "yes"}], "sections": [], "bears_on": ["C4.S1"]}]}
    assert verify.validate(manifest, good, {"C4.S1"}) == []
    assert verify.validate(manifest, {"targets": []}, {"C4.S1"})
    bad = json.loads(json.dumps(good))
    bad["targets"][0]["leads"][0]["holds"] = "maybe"
    bad["targets"][0]["bears_on"] = ["C9.S1"]
    assert len(verify.validate(manifest, bad, {"C4.S1"})) == 2


def test_card_text_is_never_source_text_nor_perspective():
    card = _card(perspective=[{"framing": "Benson reads this as lenient"}])
    text = cards.card_text(card)
    assert "Cartaginem" not in text and "Benson" not in text and "Could someone" in text and "forgiven" in text
    assert "how long the penance" not in text
