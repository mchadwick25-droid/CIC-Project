"""The subject lookup returns what the held layers link, says whose words they are, and says what it cannot tell."""
import json
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ask
import build
import store


@pytest.fixture(scope="module")
def held(tmp_path_factory):
    target = tmp_path_factory.mktemp("release") / "library.sqlite"
    build.build(target)
    return ask.Subjects(target)


@pytest.fixture(scope="module")
def records():
    return {p: json.loads(p.read_text(encoding="utf-8")) for p in (build.CONTEXT / "candidates").rglob("*.json")}


def test_every_passage_link_in_the_records_is_found_and_none_is_added(held, records):
    want = Counter(q for r in records.values() for p in r["passages"] for q in p["questions"])
    got = {q[2:]: held.ask(q[2:], limit=0)["found"]["passages"] for q, k in held.kind.items() if k == "question" and q != ask.RESERVED}
    assert {q: n for q, n in got.items() if n} == dict(want)


def test_a_passage_keeps_its_speaker_limit_lines_and_every_question(held, records):
    at = {str(p.relative_to(store.REPO)): r for p, r in records.items()}
    for found in held.ask("C9.S5", limit=None)["passages"]:
        own = next(p for p in at[found["record"]]["passages"] if p["id"] == found["id"].split("/")[1])
        assert (found["speaker"], found["limit"], found["says"]) == (own["speaker"], own["limit"], own["establishes"])
        assert found["places"][0]["lines"] == own["lines"] and found["questions"] == sorted(f"Q:{q}" for q in own["questions"])
        assert found["confidence"] is None and found["checked"] in ("checked", "checked and audited")


def test_all_98_founding_questions_and_28_cells_can_be_asked(held):
    canon = [t for t, k in held.kind.items() if k == "canon_question"]
    cells = [t for t, k in held.kind.items() if k == "canon_cell"]
    assert (len(canon), len(cells)) == (98, 28)
    for t in canon:
        found = held.ask(t[3:], limit=0)
        assert found["cells"] and found["found"]["world records"]
        assert found["sub_questions"] or any("no sub-question" in c for c in found["cannot tell"])
    assert held.ask(held.label[canon[0]], limit=0)["question"] == canon[0]


def test_filters_narrow_and_say_which_shelf_matched(held):
    every, one = held.ask("C6.S2", limit=None), held.ask("C6.S2", tradition="donatism", limit=None)
    assert {p["id"] for p in one["passages"]} < {p["id"] for p in every["passages"]}
    assert all({s["tradition"] for s in p["matched shelves"]} == {"CFT:donatism"} for p in one["passages"])
    assert {r["tradition"] for r in one["world records"]} == {"CFT:donatism"}
    era = held.ask("C6.S2", era=7, role="tradition", limit=None)
    assert era["passages"] and all(s["era"] == 7 and s["role"] == "tradition" for p in era["passages"] for s in p["matched shelves"])
    assert len(held.ask("C6.S2", limit=3)["passages"]) == 3 and every["found"]["passages"] > 3


def test_testimony_in_an_opponents_book_stays_findable_and_is_not_given_to_its_author(held):
    found = held.ask("C9.S3", tradition="donatism", speaker="Petilian", limit=None)["passages"]
    assert found and all(p["work"]["author"] == "augustine" and p["speaker is"] != ask.OWN and p["form"] == ask.QUOTED for p in found)
    assert all(p["speaker's tradition"] == "not recorded" and p["outside view of"] == ["Donatism"] for p in found)
    assert any("own tradition is not recorded" in c for c in held.ask("C9.S3", tradition="donatism")["cannot tell"])


def test_augustine_stays_on_the_donatist_shelf_as_an_outside_view(held):
    under = [p for q, k in held.kind.items() if k == "question" and q != ask.RESERVED for p in held.ask(q[2:], tradition="donatism", limit=None)["passages"]]
    his = [p for p in under if p["work"]["author"] == "augustine"]
    assert len({p["work"]["id"] for p in his}) >= 15 and all({s["role"] for s in p["matched shelves"]} == {"context"} for p in his)
    assert any("Latin Pastoral" in name for p in his for name in p["work"]["shelved as its own by"])
    assert all(p["caution"] for p in his if p["speaker is"] == ask.OWN) and not any(p["caution"] for p in his if p["speaker is"] != ask.OWN)


def test_a_shelf_that_claims_an_opponents_book_is_flagged(held):
    assert any("another tradition's shelf also calls its own" in c for c in held.ask("C4.S3", tradition="pelagianism")["cannot tell"])


@pytest.mark.parametrize("speaker, author, how", [
    ("Petilian quoted at length, then Augustine", "augustine", ask.QUOTED), ("Augustine, reporting Emeritus", "augustine", ask.TOLD),
    ("The editor, Boretius", "capitulatio partibus saxoniae", ask.SCHOLAR), ("The tract's writer, taken by the editor to be Hus", "hus", ask.PLAIN),
    ("Hubmaier, answering an objection", "hubmaier", ask.PLAIN), ("Hincmar", "prudentius troyes", ask.UNSTATED)])
def test_how_the_words_reach_us_is_read_from_the_record_or_left_open(speaker, author, how):
    assert ask.form(speaker, ask.whose(speaker, author)) == how


@pytest.mark.parametrize("speaker, author, reading", [
    ("Augustine, preaching", "augustine", ask.OWN), ("Justin, speaking for Christians", "justin_martyr", ask.OWN), ("Gracián", "gracian", ask.OWN),
    ("Augustine, quoting the monks' excuse", "augustine", ask.CARRIES), ("Augustine, narrating; Monica's words as he reports them", "augustine", ask.CARRIES),
    ("Quadratus, as quoted by Eusebius", "quadratus", ask.GIVEN), ("Petilian quoted at length, then Augustine", "augustine", ask.BOTH),
    ("Hincmar", "prudentius troyes", ask.OTHER), ("The narrator", "cyril scythopolis", ask.UNNAMED), ("Archbishop Peter of Mainz", "peter damian", ask.UNSETTLED),
    ("Macrobius", "donatist anonymous passio authors", ask.UNSETTLED), (None, "augustine", ask.UNSETTLED), ("Augustine", None, ask.UNSETTLED)])
def test_who_speaks_is_read_from_the_held_words_or_left_open(speaker, author, reading):
    assert ask.whose(speaker, author) == reading


def test_the_reserved_safety_question_is_not_looked_up(held):
    assert set(held.ask("C14.S9")) == {"question", "asked", "reserved"}
    assert not held.into[ask.RESERVED, "bears on"] and not held.into[ask.RESERVED, "asked within"]


def test_an_unknown_or_doubtful_name_is_refused(held):
    for call in (lambda: held.ask("C99.S1"), lambda: held.ask("C6.S2", tradition="church")):
        with pytest.raises(LookupError):
            call()


def test_nothing_found_is_never_called_agreement_or_absence(held):
    found = held.ask("C15.S3")
    assert not found["found"]["passages"] and "not evidence that nothing is held" in found["cannot tell"][0]


def test_unreviewed_hits_and_coverage_links_stay_marked(held):
    states = {(held.kind[a], s) for (b, k), v in held.into.items() if k == "bears on" for a, _, s in v}
    assert states == {("passage", "held"), ("search_hit", "coverage map"), ("world_record", "coverage map"), ("world_record", "reviewed")}


def test_the_answer_is_plain_data_and_the_same_each_time(held):
    once = json.dumps(held.ask("C3.S2", tradition="donatism"), ensure_ascii=False)
    assert once == json.dumps(held.ask("C3.S2", tradition="donatism"), ensure_ascii=False)
