import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))

import delivery  # noqa: E402

RECORDS = {
    "syr.term.qyama": {"id": "syr.term.qyama", "record_type": "term", "text": "The covenant: men and women vowed to celibacy and service."},
    "syr.dw.covenant": {"id": "syr.dw.covenant", "record_type": "doctrinal_witness",
                        "text": "Men and women took the same vow of celibacy and service."},
}


def test_paragraphs_without_a_citation_are_dropped_and_the_rest_ships():
    raw = ("No.\n\nMen and women took the same vow of celibacy and service [[syr.term.qyama]].\n\n"
           "That does not prove no man ever used the vow to control a woman.")
    fixed = delivery.repair(raw, RECORDS, {})
    assert fixed["how"] == "paragraphs" and fixed["kept"] == 1 and fixed["dropped"] == 2
    assert "same vow" in fixed["text"] and "No." not in fixed["text"]


def test_with_no_cited_paragraph_the_answer_record_ships():
    fixed = delivery.repair("Nothing we wrote answers that.\n\nIt is a hard question.", RECORDS, {"doctrinal_witness": ["syr.dw.covenant"]})
    assert fixed["how"] == "answer_record" and fixed["record_id"] == "syr.dw.covenant" and fixed["text"].strip()


def test_with_neither_the_set_aside_stands():
    fixed = delivery.repair("Nothing we wrote answers that.", RECORDS, {})
    assert fixed["how"] == "none" and fixed["text"] == ""
