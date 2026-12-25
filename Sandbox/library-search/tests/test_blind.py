import json

import pytest

from library_search import blind


@pytest.fixture
def pooled():
    texts = {"p1": "one", "p2": "two", "p3": "three"}
    return [blind.pool("q1", "Why?", {"old": ["p1", "p2"], "new": ["p3", "p1"]}, texts, 2, "seed")]


def test_the_reader_never_sees_the_systems_or_ids(pooled, tmp_path):
    path = blind.write_batches(pooled, tmp_path / "out", 5)[0]
    seen = path.read_text(encoding="utf-8")
    assert len(json.loads(seen)["items"][0]["passages"]) == 3
    assert not any(word in seen for word in ("p1", "p3", "old", "new"))


def test_grades_are_checked_and_scored(pooled, tmp_path):
    keys = [p["key"] for p in pooled]
    number = {p: n for n, p in keys[0]["passages"].items()}
    reply = tmp_path / "g.json"
    reply.write_text(json.dumps({"grades": [{"question_id": "q1", "grades": {number["p1"]: 0, number["p2"]: 1, number["p3"]: 3}}]}))
    result = blind.summarise(keys, blind.read_grades(tmp_path, keys), "new", "old", (1, 2))
    assert result["top 1"]["new against old"] == {"wins": 1, "losses": 0, "p": 1.0}
    assert result["top 2"]["old"]["useful_passages"] == 0
    reply.write_text(json.dumps({"grades": [{"question_id": "q1", "grades": {"1": 9}}]}))
    with pytest.raises(ValueError):
        blind.read_grades(tmp_path, keys)
