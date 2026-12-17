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
        {"row_id": "r7", "work": "The Marburg Articles of 1529", "source_file": "marburg.txt", "role": "tradition"},
        {"row_id": "r8", "work": "The Philocalia of Origen", "source_file": "philocalia.txt", "role": "tradition"},
        {"row_id": "r9", "work": "Gregory of Nyssa, Homilies on Ecclesiastes", "author": "gregory_nyssa", "source_file": "nyssa.txt",
         "role": "tradition"},
        {"row_id": "r10", "work": "Council of Nicaea, subscription lists, 325", "source_file": "nicaea.txt", "role": "tradition"},
        {"row_id": "r11", "work": "The Consensus Tigurinus", "source_file": "consensus.txt", "role": "tradition"},
        # an author's volume that carries a work named for the man it answers, and that man's own work
        {"row_id": "r12", "work": "Basil, Opera omnia, PG 29: Hexaemeron, Against Eunomius I-III", "author": "basil",
         "source_file": "basil_pg29.txt", "role": "tradition"},
        {"row_id": "r13", "work": "The First Apology", "author": "eunomius", "source_file": "eunomius.txt", "role": "context"},
        # a work about two of the map's authors, by a third
        {"row_id": "r14", "work": "Jerome, Lives of Illustrious Men: Basil, Gregory of Nyssa", "author": "jerome",
         "source_file": "jerome.txt", "role": "context"},
    ] + [
        # common words: "Articles" and "Ecclesiastical" are carried by too many rows to name a work alone
        {"row_id": f"c{i}", "work": f"{title} {i}", "source_file": f"common{i}.txt", "role": "tradition"}
        for i, title in enumerate(["Articles of Smalcald", "Articles of Visitation", "Articles of Religion", "Articles of Faith",
                                   "Ecclesiastical History, book", "Ecclesiastical Canons, series", "Ecclesiastical Letters, part",
                                   "Ecclesiastical Orders, part", "Ecclesiastical Polity, book", "Eastern Councils", "Eastern Canons",
                                   "Eastern Fathers", "Western Councils", "Western Canons", "Western Fathers"])
    ],
}
WINDOW = {"start": 100, "end": 600}


@pytest.fixture(autouse=True)
def library(tmp_path, monkeypatch):
    maps, texts = tmp_path / "map", tmp_path / "texts"
    maps.mkdir()
    texts.mkdir()
    (maps / "test-census.yaml").write_text(yaml.safe_dump(MAP))
    for name in ("cr27_confutatio.txt", "mansi6.txt", "hymns.txt", "sermons.txt", "marburg.txt", "philocalia.txt",
                 "nyssa.txt", "nicaea.txt", "consensus.txt", "basil_pg29.txt", "eunomius.txt", "jerome.txt"):
        (texts / name).write_text("x")
    for i in range(15):
        (texts / f"common{i}.txt").write_text("x")
    (texts / "letters.txt").write_text("Dear friend,\nThe man from Zurich, Zwingli, wrote again.\n")
    monkeypatch.setattr(absence, "MAP_DIR", maps)
    monkeypatch.setattr(absence, "TEXTS_DIR", texts)
    for fn in (absence.map_rows, absence._document_frequency, absence._person_names):
        fn.cache_clear()
    yield
    for fn in (absence.map_rows, absence._document_frequency, absence._person_names):
        fn.cache_clear()


def _rec(rid, rtype, **fields):
    return {rid: {"id": rid, "world_id": "test-world", "record_type": rtype, "status": "ready", **fields}}


def test_a_row_whose_file_is_not_vendored_is_not_a_vendored_work():
    assert [r["row_id"] for r in absence.map_rows("test-census")][:5] == ["r1", "r2", "r4", "r5", "r6"]
    assert "r3" not in [r["row_id"] for r in absence.map_rows("test-census")]


def test_a_sentence_is_found_by_its_first_person_absence_form():
    text = "We read it often. We do not hold that treatise. We do not hold it as a doctrine. It has not come down to you."
    assert absence.absence_sentences(text) == ["We do not hold that treatise.", "It has not come down to you."]


def test_a_lost_work_voiced_in_the_traditions_own_terms_passes():
    records = _rec("w.limit.a", "honest_limit", statement="Her own letters were burned when the church was taken. We do not hold her sermons.")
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


# Each sentence below is an absence form the rule catches.
@pytest.mark.parametrize("sentence", [
    "We do not hold the Confutation.",  # one distinctive title word
    "The Marburg Articles have not come down to you.",  # a common word ("Articles") beside a rare one
    "The Philocalia has not come down to you.",  # the title opens the sentence
    "Gregory's homilies on Ecclesiastes have not come down to you.",  # a title word beside a common stem
    "Rome's Confutation does not survive.",
    "Rome's Confutation is lost.",
    "No account tells what the Confutation argued.",
    "We cannot show you the Consensus Tigurinus.",
    "The Consensus Tigurinus reaches us only as quoted.",
    "The subscription lists of 325 are lost.",  # a year below 1000, inside the world's window
])
def test_a_library_gap_the_review_found_is_caught(sentence):
    records = _rec("w.limit.a", "honest_limit", statement=sentence)
    assert len(gates.gate_absence_voiced(records, {}, REGISTRY)) == 1


@pytest.mark.parametrize("sentence", [
    "Her own letters were burned when the church was taken.",
    "The account the council kept is lost; we know it only from one bishop's retelling.",
    "The sermons of that year do not survive.",
    "No account tells how the Eastern churches or the Western churches felt.",  # common words name no work
    "The creed of 800 is lost.",  # a year outside the world's window names no work
    "The Archbishop's letters were burned, and Rome never answered.",
])
def test_a_lost_work_voiced_in_the_traditions_own_terms_still_passes(sentence):
    records = _rec("w.limit.a", "honest_limit", statement=sentence)
    assert gates.gate_absence_voiced(records, {}, REGISTRY) == []


def test_a_rare_word_in_the_sentence_before_does_not_name_the_work_alone():
    records = _rec("w.limit.a", "honest_limit", statement="The Confutation came in August. Her own letters were burned when the church was taken.")
    assert gates.gate_absence_voiced(records, {}, REGISTRY) == []


def test_the_new_absence_forms_are_found_as_absence_sentences():
    text = ("The record is lost. It does not survive. No account tells it. No text says it. It reaches us only in pieces. "
            "We cannot show you the page. We cannot give you the page.")
    assert len(absence.absence_sentences(text)) == 7


def _modern_source(**fields):
    base = dict(work="The Marburg Articles of 1529", author="A. Scholar")
    return _source(**{**base, **fields})


def test_a_records_own_in_copyright_wording_does_not_exempt_a_pre_1931_imprint():
    # The vendored file's rights line is pd-us-by-date; a record that names a 1930 imprint and calls it in copyright is wrong.
    records = _modern_source(edition="Rome, 1930 -- in copyright, never vendored", rights_status="in-copyright; never vendored",
                             citation="A. Scholar, The Marburg Articles of 1529 (Rome: Vatican Press, 1930)")
    assert len(gates.gate_unvendored_but_mapped(records, {}, REGISTRY)) == 1


def test_a_copyrighted_modern_translation_is_credited_for_a_modern_imprint():
    records = _modern_source(edition="The 1981 translation is copyrighted and excluded", rights_status="in-copyright modern publication",
                             citation="A. Scholar, The Marburg Articles of 1529 (Baltimore: Hopkins, 1981)")
    assert gates.gate_unvendored_but_mapped(records, {}, REGISTRY) == []


def test_a_modern_translation_named_in_the_edition_text_does_not_exempt_the_ancient_work():
    # cappadocian.source.basil-against-eunomius: its edition text called the only complete English
    # translation copyrighted, and the gate took that as the record's own rights; its rights_status
    # claims no copyright, so the record is for the ancient work, whose Greek the map lists.
    records = _source(work="Basil, Against Eunomius (books 1-3; later books spurious, Widely Accepted)", author="Basil of Caesarea",
                      edition="No open edition acquired -- the only complete English translation (2011) is copyrighted and excluded",
                      rights_status="not applicable to the treatise itself - no text of it is vendored",
                      citation="Basil of Caesarea, Against Eunomius (books 1-3)")
    findings = gates.gate_unvendored_but_mapped(records, {}, REGISTRY)
    assert len(findings) == 1 and "basil_pg29.txt" in findings[0]


def test_a_work_named_for_the_man_it_answers_is_found_by_its_author_and_that_name():
    # The opponent's name is the title's subject, not an author word to set aside.
    records = _source(work="Basil, Against Eunomius", author="Basil of Caesarea")
    findings = gates.gate_unvendored_but_mapped(records, {}, REGISTRY)
    assert len(findings) == 1 and "basil_pg29.txt" in findings[0]


@pytest.mark.parametrize("work, author", [
    ("Against Eunomius", "Philostorgius"),  # the same subject by another author is another work
    ("Eunomius, the Apology for the Apology", "Eunomius of Cyzicus"),  # one shared word that names no person
    # the title is more than the one name, so the same-author rule does not apply, and Eunomius is its one word the row carries
    ("Basil, Against Eunomius and the Sabellians, with the Anomoean creed", "Basil of Caesarea"),
])
def test_a_shared_name_alone_does_not_name_another_work(work, author):
    records = _source(work=work, author=author)
    assert gates.gate_unvendored_but_mapped(records, {}, REGISTRY) == []


def test_a_title_that_shares_only_its_subjects_names_with_a_row_by_another_author_names_another_work():
    # A study of Basil and Gregory of Nyssa is not Jerome's Lives, which names the same two men.
    records = _source(work="Basil and Gregory of Nyssa", author="A. Historian", rights_status="public-domain")
    assert gates.gate_unvendored_but_mapped(records, {}, REGISTRY) == []


@pytest.mark.parametrize("rights_status", [
    # rzg.source.ecclesiastical-ordinances-1541: the copyright clause is about another edition
    "public-domain; 1871 imprint, as recorded in cic/texts/REGISTRY.yaml. A 1977 modern translation of the Articles "
    "exists in a modern series (in-copyright); it is not vendored and no record rests on it",
    # cappadocian.source.evagrius-ponticus-cappadocian-formation-fact: copyright named only to deny it
    "not applicable in the ordinary sense -- no text exists to hold rights over; this row records a documentary fact, "
    "not a copyrighted or public-domain work.",
    "not a copyrighted or public-domain work: a documentary fact",
])
def test_a_rights_status_that_does_not_claim_copyright_for_what_the_record_cites_does_not_exempt_it(rights_status):
    records = _modern_source(rights_status=rights_status, citation="A. Scholar, The Marburg Articles of 1529")
    findings = gates.gate_unvendored_but_mapped(records, {}, REGISTRY)
    assert len(findings) == 1 and "marburg.txt" in findings[0]


def test_a_copyright_claim_that_says_not_about_something_else_still_exempts():
    records = _modern_source(rights_status="in-copyright, not vendored",
                             citation="A. Scholar, The Marburg Articles of 1529 (Oxford 2005)")
    assert gates.gate_unvendored_but_mapped(records, {}, REGISTRY) == []


def test_a_long_title_matches_by_its_names_not_by_half_its_words():
    records = _source(
        work="The Marburg Articles of 1529 and the Philocalia, with the long list of every bishop who signed them in the east and the west",
        author="A. Scholar")
    assert len(gates.gate_unvendored_but_mapped(records, {}, REGISTRY)) == 1
