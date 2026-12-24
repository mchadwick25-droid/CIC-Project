"""Checks on the proposal. Run: python3 -m pytest -q -p no:cacheprovider <this file>   (after `engine.m2.cli restore lpc`)"""
import json
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare


@pytest.fixture(scope="module")
def bench():
    return compare.Bench()


def test_no_label_leaves_every_offer_as_it_is_today(bench):
    for q in bench.questions:
        bench_label, bench.label = bench.label, lambda _: None
        try:
            assert bench.offer("A", q)["ids"] == bench.offer("E", q)["ids"] == bench.offer("F", q)["ids"]
        finally:
            bench.label = bench_label


def test_a_label_with_no_mapped_record_leaves_the_offer_as_it_is_today(bench):
    subs = compare.overlay(bench.trees["today"][1].load_sidecar(compare.SIDECAR), found=True, judged=True)["subquestions"]
    empty = next(k for k, v in subs.items() if not v["records"])
    for q in bench.questions:
        assert bench.offer("A", q)["ids"] == bench.offer("E", q, empty)["ids"] == bench.offer("F", q, empty)["ids"]


def test_every_finding_link_is_the_one_the_finding_run_passed(bench):
    final = json.loads(compare.FINDING.read_text())
    links = yaml.safe_load((compare.HERE / "proposed-mapping.yaml").read_text())["from_finding"]
    assert len(links) == 19
    for sub_question, ids in links.items():
        finding = final[sub_question.removesuffix("a")]
        assert finding["outcome"] == "pass"
        assert " ".join(bench.records[ids[0]]["text"].split()) == " ".join(finding["proposal"]["quote"].split()), sub_question


def test_no_offer_outgrows_the_cap_the_router_already_has(bench):
    for q in bench.questions:
        for arm in "EF":
            assert len(bench.offer(arm, q)["ids"]) <= max(12, len(bench.offer("D", q)["ids"]))


def test_reviewed_records_are_only_added_to(bench):
    routing = bench.trees["today"][1]
    reviewed = routing.load_sidecar(compare.SIDECAR)
    proposed = compare.overlay(reviewed, found=True, judged=True)
    for sub_question, entry in reviewed["subquestions"].items():
        assert (entry["records"] or []) == (proposed["subquestions"][sub_question]["records"] or [])[: len(entry["records"] or [])]
