"""The absence gates: a gap in the Library is never voiced as the
tradition's own absence (engine.m1.absence, gate_absence_voiced and
gate_unvendored_but_mapped)."""
import pytest
import yaml

from engine.m1 import absence, gates

REGISTRY = {"t": {"world_id": "test-world", "census_id": "test-census", "time_window": {"start": 100, "end": 600}}}
MAP = {
    "atlas_id": "test-census",
    "works": [
        {"row_id": "r1", "work": "The Confutatio and the Apologia of the Augsburg Confession (Corpus Reformatorum 27)",
         "source_file": "cr27_confutatio.txt", "role": "tradition"},
        {"row_id": "r2", "work": "Council of Chalcedon, sessions I-III, Latin, in Mansi tom. 6",
         "source_file": "mansi6.txt", "role": "tradition"},
        {"row_id": "r3", "work": "The Edict of 391, full text", "source_file": "not_in_the_library.txt", "role": "tradition"},
        {"row_id": "r4", "work": "Letters of a Teacher", "source_file": "letters.txt", "role": "tradition"},
        {"row_id": "r5", "work": "Hymns of the Eastern Churches", "source_file": "hymns.txt", "role": "tradition"},
        {"row_id": "r6", "work": "Sermons of the Western Churches", "source_file": "sermons.txt", "role": "tradition"},
    ],
}


@pytest.fixture(autouse=True)
def library(tmp_path, monkeypatch):
    maps, texts = tmp_path / "map", tmp_path / "texts"
    maps.mkdir()
    texts.mkdir()
    (maps / "test-census.yaml").write_text(yaml.safe_dump(MAP))
    for name in ("cr27_confutatio.txt", "mansi6.txt", "hymns.txt", "sermons.txt"):
        (texts / name).write_text("x")
    (texts / "letters.txt").write_text("Dear friend,\nThe man from Zurich, Zwingli, wrote again.\n")
    monkeypatch.setattr(absence, "MAP_DIR", maps)
    monkeypatch.setattr(absence, "TEXTS_DIR", texts)
    for fn in (absence.map_rows, absence._document_frequency):
        fn.cache_clear()
    yield
    for fn in (absence.map_rows, absence._document_frequency):
        fn.cache_clear()


def _rec(rid, rtype, **fields):
    return {rid: {"id": rid, "world_id": "test-world", "record_type": rtype, "status": "ready", **fields}}


def test_a_row_whose_file_is_not_vendored_is_not_a_vendored_work():
    assert [r["row_id"] for r in absence.map_rows("test-census")] == ["r1", "r2", "r4", "r5", "r6"]


def test_a_sentence_is_found_by_its_first_person_absence_form():
    text = "We read it often. We do not hold that treatise. We do not hold it as a doctrine. It has not come down to you."
    assert absence.absence_sentences(text) == ["We do not hold that treatise.", "It has not come down to you."]


def test_a_lost_work_voiced_in_the_traditions_own_terms_passes():
    records = _rec("w.limit.a", "honest_limit", statement="Her own letters have not come down to you. We do not hold her sermons.")
    assert gates.gate_absence_voiced(records, {}, REGISTRY) == []


def test_a_library_gap_voiced_as_the_traditions_absence_fails():
    records = _rec("w.limit.a", "honest_limit",
                   statement="Rome answered our confession. We hold no text of the Roman Confutatio, only what our Apologia quotes.")
    findings = gates.gate_absence_voiced(records, {}, REGISTRY)
    assert len(findings) == 1
    assert findings[0].startswith("w.limit.a.statement:") and "cr27_confutatio.txt" in findings[0]


def test_the_work_may_be_named_in_the_sentence_before_the_absence():
    records = _rec("w.force.a", "force", description="The acts of Chalcedon were printed in Mansi's volume six. Nothing we hold confirms them.")
    assert len(gates.gate_absence_voiced(records, {}, REGISTRY)) == 1


def test_a_guard_field_is_read_too():
    records = _rec("w.quote.a", "quote", use_note={"not_for": ["Rome's Confutatio in its own words, since we do not hold the Apologia's source"]})
    assert len(gates.gate_absence_voiced(records, {}, REGISTRY)) == 1


def test_an_analytic_record_may_state_the_library_gap():
    records = _rec("w.limit.a", "honest_limit", voice="analytic",
                   statement="We hold no text of the Roman Confutatio, only what our Apologia quotes.")
    assert gates.gate_absence_voiced(records, {}, REGISTRY) == []


def test_an_unvoiced_field_may_state_the_library_gap():
    records = _rec("w.limit.a", "honest_limit", statement="The reply was written.",
                   why_sources_cannot_answer="We hold no text of the Roman Confutatio, only what our Apologia quotes.")
    assert gates.gate_absence_voiced(records, {}, REGISTRY) == []


def test_a_common_word_names_no_work():
    records = _rec("w.limit.a", "honest_limit", statement="Nothing we hold says how the Eastern churches or the Western churches felt.")
    assert gates.gate_absence_voiced(records, {}, REGISTRY) == []


def test_a_claim_that_no_text_names_someone_is_tested_against_the_mapped_texts():
    records = _rec("w.limit.a", "honest_limit", statement="No text we hold names Zwingli or the meeting at Marburg.")
    findings = gates.gate_absence_voiced(records, {}, REGISTRY)
    assert len(findings) == 1 and "letters.txt" in findings[0] and "Zwingli" in findings[0]


def test_a_name_no_mapped_text_carries_is_a_true_absence():
    records = _rec("w.limit.a", "honest_limit", statement="No text we hold names Oecolampadius.")
    assert gates.gate_absence_voiced(records, {}, REGISTRY) == []


def _source(**fields):
    return {"w.source.a": {"id": "w.source.a", "world_id": "test-world", "record_type": "source", "kind": "unvendored", **fields}}


def test_a_source_marked_unvendored_whose_work_the_map_lists_fails():
    records = _source(work="The Confutatio and the Apologia of the Augsburg Confession", author="Melanchthon")
    findings = gates.gate_unvendored_but_mapped(records, {}, REGISTRY)
    assert len(findings) == 1 and "cr27_confutatio.txt" in findings[0]


def test_a_source_marked_unvendored_whose_work_the_map_does_not_list_passes():
    records = _source(work="The Edict of 391", author="Theodosius")
    assert gates.gate_unvendored_but_mapped(records, {}, REGISTRY) == []


def test_a_vendored_source_is_not_tested():
    records = _source(work="The Confutatio and the Apologia of the Augsburg Confession", kind="vendored")
    assert gates.gate_unvendored_but_mapped(records, {}, REGISTRY) == []


def test_modern_scholarship_is_a_different_work_from_an_older_edition():
    records = _source(work="Hymns of the Eastern Churches", author="A. Scholar",
                      rights_status="in-copyright modern scholarship or translation; deliberately excluded from vendoring on rights grounds")
    assert gates.gate_unvendored_but_mapped(records, {}, REGISTRY) == []


def test_the_definitions_own_examples_are_found_as_absence_statements():
    from engine.m1 import horizon

    rule = horizon.definition()["absence"]
    assert all(absence.absence_sentences(line) for line in rule["library_gap"])
    assert absence.absence_sentences(rule["lost_work"][0])
