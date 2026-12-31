import math

from search.benchrun import sign_test_p


def test_sign_test_matches_the_binomial():
    assert sign_test_p(0, 0) == 1.0
    assert math.isclose(sign_test_p(10, 0), 2 / 1024)
    assert sign_test_p(30, 10) < 0.01 and sign_test_p(12, 8) > 0.5


def test_query_level_pairing_counts_one_query_once():
    from search.benchrun import summarise
    ranks = lambda kw, me: {"keyword_unlensed": None, "keyword": kw, "meaning": me, "fused": me, "fused_seeds": me}
    cases = [{"cell": "c", "wording_id": "q", "gold_in_lens": True, "rank": ranks(None, 3)} for _ in range(3)]
    result = summarise(cases)
    assert result["total_cases"] == 3 and result["total_queries"] == 1
    assert result["hits"]["meaning"][5] == 3 and result["query_hits"]["meaning"][5] == 1
    assert result["paired_at_query_level"]["meaning vs keyword @5"]["wins"] == 1
