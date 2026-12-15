import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest  # noqa: E402

from index.contract import Passage  # noqa: E402
from reading_cards import cardcheck, cards, claimcheck  # noqa: E402


def _leads(text, style="arabic"):
    return leads.find_leads(text.split("\n"), 1, len(text.split("\n")), "s", "f", "x", style)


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


def test_card_text_is_never_source_text_nor_perspective():
    card = _card(perspective=[{"framing": "Benson reads this as lenient"}])
    text = cards.card_text(card)
    assert "Cartaginem" not in text and "Benson" not in text and "Could someone" in text and "forgiven" in text
    assert "how long the penance" not in text
