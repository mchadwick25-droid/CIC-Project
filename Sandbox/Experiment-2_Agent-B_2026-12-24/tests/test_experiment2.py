"""Checks on the experiment's own claims. Run: python3 -m pytest Sandbox/Experiment-2_Agent-B_2026-12-24/tests"""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "tools"))
import common  # noqa: E402

OFFERS = json.loads((HERE / "results/offers.json").read_text())


@pytest.fixture(scope="module")
def world():
    return common.World()


def offer(world, arm, qid, sub_question):
    q = next(q for q in common.december() if q["id"] == qid)
    result, _ = common.run_arm(world, arm, message=q["text"], asks=q["asks"], reader_kind=q["reader_kind"], sub_question=sub_question)
    return [c["id"] for c in result["candidates"]]


def test_all_twenty_questions_ran_and_the_baseline_reproduces_december():
    assert len(OFFERS) == 20
    assert [q for q, o in OFFERS.items() if not o["baseline_equals_december"]] == ["lpc-pf-20"]


def test_the_patch_changes_nothing_when_no_sub_question_is_named(world):
    for q in common.december():
        plain, patched = (world.offer(message=q["text"], asks=q["asks"], reader_kind=q["reader_kind"], patched=p)[1] for p in (False, True))
        assert plain == patched, q["id"]


def test_a_sub_question_never_pulls_in_keyword_fill(world):
    for q in common.december():
        result, _ = common.run_arm(world, "B_proposed", message=q["text"], asks=q["asks"], reader_kind=q["reader_kind"], sub_question=q["subquestion"])
        assert not [c["id"] for c in result["candidates"] if c.get("retrieval_fill") and c["cell"] == q["subquestion"]]


def test_additions_are_additive_and_name_real_records(world):
    rows = common.additions()
    assert len(rows) == 21 and sum(r["from"] == "passage-finding" for r in rows) == 19
    for r in rows:
        assert r["record"] in world.records and r["sub_question"] in world.sidecar["subquestions"]
        assert r["record"] not in world.sidecar["subquestions"][r["sub_question"]]["records"]


def test_the_john_reading_is_reached_only_with_the_new_pairing(world):
    john = "lpc.quote.in-the-beginning-was-the-word-o-glorious-preaching"
    assert john not in offer(world, "A0_baseline", "lpc-pf-12", None)
    assert john not in offer(world, "A1_routing_existing_map", "lpc-pf-12", "C5.S8")
    assert offer(world, "B_proposed", "lpc-pf-12", "C5.S8")[0] == john


def test_an_unnamed_or_unheld_sub_question_gives_the_baseline_offer(world):
    assert offer(world, "B_proposed", "lpc-pf-12", None) == offer(world, "A0_baseline", "lpc-pf-12", None)
    assert offer(world, "B_proposed", "lpc-pf-12", "C5.S3") == offer(world, "A0_baseline", "lpc-pf-12", None)


def test_the_real_turn_path_sends_the_voice_the_same_offer():
    for name, arm in (("baseline", "A0_baseline"), ("proposed", "B_proposed")):
        rows = json.loads((HERE / f"results/turn_path_{name}.json").read_text())
        assert all(rows[q]["offered"] == o["arms"][arm]["offered"] for q, o in OFFERS.items())
