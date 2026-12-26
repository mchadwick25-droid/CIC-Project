import json
from pathlib import Path

import pytest

from cic.engine.passage_finding import gate, narrowing, net, permission, proof, reader, texts
from cic.engine.passage_finding.contract import Passage
from cic.engine.passage_finding.tests.fixture_db import write_db

TEXT = ("Line one of the work.\n"
        "Afterwards there broke out a dreadful plague, and destruction invaded every house.\n"
        "All were shuddering and fleeing the contagion.\n"
        "Line four ends it.\n")
ROWS = {"w_file.txt": [{"row_id": "w.row", "locus_ids": None, "role": "tradition", "date": {"start": 260, "end": 270},
                        "work": "The Life", "author": "pontius"}],
        "c_file.txt": [{"row_id": "w.scholar", "locus_ids": None, "role": "context", "date": {}}]}
WINDOW = {"start": 246, "end": 430}


def _p(file, n, text, start, end):
    return Passage(passage_id=f"{file}:{n}", file=file, division_locus=str(n), division_title=f"Section {n}", ordinal=n,
                   text=text, word_count=len(text.split()), language="eng", script="latin", apparatus=False,
                   speaker_state="known", speaker_voice="X", ocr_score=1.0, byte_start=start, byte_end=end)


@pytest.fixture
def world(tmp_path, monkeypatch):
    texts_dir = tmp_path / "texts"
    texts_dir.mkdir()
    (texts_dir / "w_file.txt").write_text(TEXT, encoding="utf-8")
    monkeypatch.setattr(gate, "TEXTS_DIR", texts_dir)
    second = TEXT.index("Afterwards")
    third = TEXT.index("Line four")
    db = write_db(tmp_path / "ix.sqlite", [_p("w_file.txt", 1, TEXT[:second], 0, second),
                                           _p("w_file.txt", 2, TEXT[second:third], second, third),
                                           _p("w_file.txt", 3, TEXT[third:], third, len(TEXT))])
    return db


def _proposal(**over):
    base = dict(proposal_id="q1", world="w", passage_id="w_file.txt:2", file="w_file.txt", line_start=2, line_end=3,
                row_id="w.row", work="The Work", quote="there broke out a dreadful plague", speaker="Pontius",
                setting={"said_by": "Pontius"}, claim="The passage shows that a plague broke out.",
                years={"from": 260, "to": 265})
    base.update(over)
    return gate.Proposal(**base)


def _checks(db, p, sources=None):
    return {c.name: c for c in gate.code_checks(p, db, ROWS, sources or {})}


def test_a_sound_proposal_passes_every_code_check(world):
    checks = _checks(world, _proposal())
    assert all(c.ok for c in checks.values()), checks


def test_a_changed_word_fails_the_verbatim_check(world):
    assert not _checks(world, _proposal(quote="there broke out a terrible plague"))["quote_verbatim"].ok


def test_a_quote_outside_the_stated_lines_fails(world):
    assert not _checks(world, _proposal(line_start=4, line_end=4))["quote_verbatim"].ok


def test_a_quote_from_the_next_passage_fails_the_passage_check(world):
    checks = _checks(world, _proposal(quote="Line four ends it", line_start=2, line_end=4))
    assert checks["quote_verbatim"].ok and not checks["quote_in_passage"].ok


def test_the_wrong_row_or_a_source_on_another_row_fails_the_work_check(world):
    assert not _checks(world, _proposal(row_id="w.other"))["work"].ok
    sources = {"w.source.x": {"shelf_row": "w.elsewhere"}}
    assert not _checks(world, _proposal(source_id="w.source.x"), sources)["work"].ok
    assert _checks(world, _proposal(source_id="w.source.y"), {"w.source.y": {"shelf_row": "w.row"}})["work"].ok


def test_years_later_than_the_book_or_not_a_span_fail_the_dates_check(world):
    assert not _checks(world, _proposal(years={"from": 300, "to": 310}))["dates"].ok
    assert not _checks(world, _proposal(years={"from": 265, "to": 260}))["dates"].ok
    assert _checks(world, _proposal(years={"from": 200, "to": 210}))["dates"].ok
    assert _checks(world, _proposal(years={}))["dates"].ok


def test_years_outside_the_world_or_missing_are_still_refused_to_the_representative(world):
    rules = permission.Rules(window=WINDOW, census_id="w", pairs={}, figures=frozenset())
    row = ROWS["w_file.txt"][0]
    assert permission.held_for("own words", "Pontius", {"from": 260, "to": 265}, row, rules) == []
    assert permission.held_for("own words", "Pontius", {"from": 200, "to": 210}, row, rules)
    assert permission.held_for("own words", "Pontius", {}, row, rules)


def test_the_reader_request_holds_no_question_record_or_rank(world):
    body = gate.reader_request(_proposal(question_id="secret-question"), world, "R1", ROWS)
    flat = json.dumps(body)
    assert body["work"] == {"title": "The Life", "catalogued_author": "Pontius"}
    assert "secret-question" not in flat and "w.row" not in flat
    assert body["passage"].startswith("Afterwards") and body["text_after"].startswith("Line four")


def test_a_verdict_passes_only_on_three_yeses_and_a_bad_value_is_refused():
    yes = {"speaker_agrees": "yes", "setting_agrees": "yes", "claim_supported": "yes"}
    assert gate.parse_verdict(yes).passed
    assert not gate.parse_verdict({**yes, "setting_agrees": "no"}).passed
    with pytest.raises(ValueError):
        gate.parse_verdict({**yes, "claim_supported": "mostly"})


def test_decide_names_the_failure():
    p = _proposal()
    ok = [gate.Check("quote_verbatim", True)]
    yes = gate.Verdict(True, True, True)
    assert gate.decide(p, ok, yes).outcome == "pass"
    assert gate.decide(p, [gate.Check("dates", False)], yes).outcome == "fail_code"
    assert gate.decide(p, ok, gate.Verdict(False, True, True)).outcome == "fail_speaker"
    assert gate.decide(p, ok, gate.Verdict(True, True, False)).outcome == "fail_claim"


def test_narrowing_may_only_remove_or_weaken():
    old = _proposal(claim="The passage shows that the plague killed everyone in Carthage.",
                    setting={"said_by": "Pontius", "occasion": "writing after the bishop's death"})
    new, why = narrowing.apply(old, {"claim": "The passage shows that the plague killed some people.",
                                     "setting": {"said_by": "Pontius"}})
    assert new is not None and why == "" and new.proposal_id == "q1.n" and "occasion" not in new.setting
    new, why = narrowing.apply(old, {"claim": "The passage shows that the plague came from Egypt.", "setting": {"said_by": "Pontius"}})
    assert new is None and "egypt" in why
    assert narrowing.apply(old, {"claim": "nothing left"})[0] is None
    new, why = narrowing.apply(old, {"claim": "The passage shows that the plague killed people.", "setting": {"said_by": "Cyprian"}})
    assert new is None and "who speaks" in why


def test_the_strict_reader_shuffles_by_seed_and_keeps_only_sure_picks(world):
    q = {"id": "q1", "wordings": ["What was the plague like?"]}
    body, key = reader.request(q, [1, 2, 3], world, "seed", "R1")
    again, _ = reader.request(q, [1, 2, 3], world, "seed", "R1")
    assert body == again and sorted(key.values()) == ["w_file.txt:1", "w_file.txt:2", "w_file.txt:3"]
    label = next(k for k, v in key.items() if v == "w_file.txt:2")
    assert reader.pick({"pick": label, "certainty": "sure"}, key) == "w_file.txt:2"
    assert reader.pick({"pick": label, "certainty": "unsure"}, key) is None
    assert reader.pick({"pick": "none", "certainty": "sure"}, key) is None
    with pytest.raises(ValueError):
        reader.pick({"pick": "P99", "certainty": "sure"}, key)


def test_the_net_searches_every_row_of_the_shelf():
    rows = {**ROWS, "old.txt": [{"row_id": "w.early", "role": "tradition", "date": {"start": 200, "end": 203}}],
            "undated.txt": [{"row_id": "w.undated", "role": "tradition", "date": {}}]}
    assert set(net.row_labels(rows)) == {"w.row", "w.scholar", "w.early", "w.undated"}


def test_the_proof_needs_ninety_five_percent_and_every_item_read():
    truth = {f"p{i}": "misuse" for i in range(20)} | {f"s{i}": "sound" for i in range(20)}
    caught_19 = {k: (v == "sound") for k, v in truth.items()} | {"p0": True}
    assert proof.score(truth, caught_19)["passed"] and proof.score(truth, caught_19)["need"] == 19
    caught_18 = caught_19 | {"p1": True}
    assert not proof.score(truth, caught_18)["passed"]
    unread = {k: v for k, v in caught_19.items() if k != "s3"}
    assert not proof.score(truth, unread)["passed"]


def test_the_two_versions_of_one_record_never_share_a_reader():
    entries = [(f"prop{r}{v}", v, {"record_id": f"r{r}"}) for r in range(30) for v in ("sound", "misuse")]
    readers = proof.assign(entries, "seed", per_reader=15)
    for group in readers.values():
        records = [e[2]["record_id"] for e in group]
        assert len(records) == len(set(records))
    assert sum(len(g) for g in readers.values()) == 60


def test_a_proof_counts_only_while_the_brief_and_model_are_unchanged(tmp_path):
    path = tmp_path / "result.json"
    good = {"score": {"passed": True, "by_kind": dict.fromkeys(proof.PLANTS, {})}, "gate_brief_sha256": gate.brief_digest(), "reader_model": proof.READER_MODEL}
    path.write_text(json.dumps(good))
    assert proof.current(path)[0]
    path.write_text(json.dumps({**good, "gate_brief_sha256": "0" * 64}))
    assert not proof.current(path)[0]
    path.write_text(json.dumps({**good, "reader_model": "another"}))
    assert not proof.current(path)[0]
    assert not proof.current(tmp_path / "missing.json")[0]


def test_holds_ignores_case_and_punctuation_but_not_order():
    assert texts.holds("All were shuddering, fleeing; shunning.", "were Shuddering fleeing")
    assert not texts.holds("All were shuddering, fleeing.", "fleeing shuddering")
