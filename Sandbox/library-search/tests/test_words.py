import pytest

from library_search import fuse, normalize, vocabulary
from library_search.bench import hits, paired, sign_test, split_of
from library_search.search import match_string, terms


@pytest.mark.parametrize("a, b", [("jejunii", "ieiunium"), ("episcopique", "EPISCOPVS"), ("cælum", "caelo"), ("resurrectionem", "resurrectionis")])
def test_latin_forms_share_a_key(a, b):
    assert normalize.latin_key(a) == normalize.latin_key(b)


def test_que_is_kept_where_it_belongs_to_the_word():
    assert normalize.latin_key("ubique") == "ubiqu"
    assert normalize.latin_key("populusque") == normalize.latin_key("populum")


@pytest.mark.parametrize("a, b", [("ἐπίσκοπος", "επισκοπου"), ("ΝΗΣΤΕΊΑ", "νηστείας"), ("ϑεὸς", "θεός")])
def test_greek_forms_share_a_key(a, b):
    assert normalize.greek_key(a) == normalize.greek_key(b)


def test_syriac_points_are_ignored():
    assert normalize.keys("ܐܦܝܣ̈ܩܘܦܐ", "syr") == normalize.keys("ܐܦܝܣܩܘܦܐ", "syr") != ""


def test_words_cut_at_a_line_end_are_rejoined():
    assert normalize.join_line_breaks("ad lauda- tionem Dei") == "ad laudationem Dei"
    assert normalize.join_line_breaks("Anti- Nicene") == "Anti- Nicene"


def test_the_vocabulary_file_is_sound():
    leads = vocabulary.load()
    assert leads and all(any(lead.words.values()) for lead in leads)
    assert vocabulary.expand("Did Moses pray?", "grc", leads)


def test_leads_match_inflected_words_and_phrases_only():
    leads = vocabulary.parse({"leads": [{"concept": "baptism", "ask": ["baptize"], "eng": ["laver"], "lat": ["lauacrum"]},
                                        {"concept": "charity", "ask": ["help the poor"], "eng": ["alms"]}]})
    assert vocabulary.expand("Were babies baptized?", "eng", leads) == ["laver"]
    assert vocabulary.expand("Were babies baptized?", "lat", leads) == ["lauacrum"]
    assert vocabulary.expand("Did you help the poor?", "eng", leads) == ["alms"]
    assert vocabulary.expand("Were you poor?", "eng", leads) == []


@pytest.mark.parametrize("bad", [{"concept": "x"}, {"concept": "x", "ask": ["y"], "claim": "z"}])
def test_a_bad_lead_is_refused(bad):
    with pytest.raises(vocabulary.VocabularyError):
        vocabulary.parse({"leads": [bad]})


def test_query_words_are_quoted_for_full_text():
    assert terms("Did you fast?") == ["fast"]
    assert match_string(['a "b"', "c OR d"]) == '"a b" OR "c OR d"'


def test_rank_fusion_rewards_agreement():
    joined = fuse.weighted_rrf({"a": [1, 2], "b": [3, 2]}, {"a": 1, "b": 1}, 60)
    assert joined[0][0] == 2
    assert [i for i, _ in fuse.weighted_rrf({"a": [1], "b": [2]}, {"a": 1, "b": 2}, 60)] == [2, 1]


def test_scoring():
    assert sign_test(0, 0) == 1 and sign_test(10, 0) == pytest.approx(2 / 1024)
    assert hits([1, 6, None], 5) == 1
    assert paired([1, 1, None], [None, 1, 1], 5) == {"wins": 1, "losses": 1, "p": 1.0}
    assert split_of("C1.S1") == split_of("C1.S1")
    assert {split_of(str(n)) for n in range(40)} == {"tuning", "held-out"}
