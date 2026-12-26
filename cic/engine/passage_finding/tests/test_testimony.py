"""Three questions kept apart: can a researcher find it, what is it, may a Representative use it.

The cases are held evidence. The reader's replies are fixed here; whether a reader gives them is for the seeded proof.
"""
import json
from dataclasses import asdict

import pytest

from cic.engine.passage_finding import cli, gate, net, permission, proof
from cic.engine.passage_finding.search import lens
from cic.engine.passage_finding.tests.fixture_db import write_db
from cic.engine.passage_finding.tests.test_gate import _p

WINDOW = {"start": 311, "end": 420}
FIGURES = {"Petilian", "Gaudentius", "Tyconius", "Donatus", "Marculus", "Isaac"}
SCRIPT = {
    "own.txt": "Tyconius writes that the promise was given before the law.",
    "answer.txt": "Petilian said: God has not granted to kings of the earth. Augustine answered: You are wrong.",
    "retold.txt": "You complain that your people are driven out and that your churches are taken.",
    "charge.txt": "The Circumcellions rage with clubs, and their bishops do not stop them.",
    "history.txt": "Melito wrote to the emperor: the race of the pious is now persecuted.",
    "scholar.txt": "The bishop of Cirta seems to us to have been a skilful advocate.",
    "doubt.txt": "Here begins the passion of Marculus. Isaac was led out to the soldiers.",
    "late.txt": "In the year of the council the bishops met again under Gregory.",
}
ROLES = {
    "own.txt": ("tradition", {"start": 380, "end": 385}, "tyconius"),
    "answer.txt": ("context", {"start": 400, "end": 403}, "augustine"),
    "retold.txt": ("context", {"start": 420, "end": 420}, "augustine"),
    "charge.txt": ("context", {"start": 400, "end": 412}, "augustine"),
    "history.txt": ("context", {"start": 325, "end": 325}, "eusebius"),
    "scholar.txt": ("context", {}, "monceaux"),
    "doubt.txt": ("tradition", {}, None),
    "late.txt": ("context", {"start": 594, "end": 600}, "gregory"),
}
ROWS = {f: [{"row_id": f"x.{f[:-4]}", "locus_ids": None, "role": role, "date": date, "work": f[:-4], "author": author}]
        for f, (role, date, author) in ROLES.items()}
YES = {"speaker_agrees": "yes", "setting_agrees": "yes", "claim_supported": "yes"}
PAIR = {frozenset({"donatism", "latin"}): {"relation": "mutual-awareness", "confidence": "Documented"}}


@pytest.fixture
def db(tmp_path, monkeypatch):
    folder = tmp_path / "texts"
    folder.mkdir()
    for name, text in SCRIPT.items():
        (folder / name).write_text(text, encoding="utf-8")
    monkeypatch.setattr(gate, "TEXTS_DIR", folder)
    return write_db(tmp_path / "ix.sqlite", [_p(f, 1, t, 0, len(t)) for f, t in SCRIPT.items()])


def proposal(file, speaker, quote, years, **more):
    return gate.Proposal(**{**dict(
        proposal_id="q", world="don", passage_id=f"{file}:1", file=file, line_start=1, line_end=1, row_id=f"x.{file[:-4]}",
        work=file, quote=quote, speaker=speaker, setting={"said_by": speaker}, claim="The passage shows that.", years=years), **more})


def settle(db, p, reply, rows=ROWS, pairs=None):
    verdict = gate.parse_verdict(reply)
    decision = gate.decide(p, gate.code_checks(p, db, rows, {}), verdict)
    may = permission.Rules(window=WINDOW, census_id="donatism", pairs=pairs or {}, figures=FIGURES, outsiders={"Augustine"})
    return gate.settle(p, decision, verdict, gate.shelf_row(p, rows), may)


PETILIAN = ("answer.txt", "Petilian", "God has not granted to kings of the earth", {})


# Can a researcher find it?

def test_every_row_is_searched_whatever_its_role_or_date(db):
    assert set(net.row_labels(ROWS)) == {f"x.{f[:-4]}" for f in SCRIPT}
    found = lens.lens_ids(db, ROWS, list(net.row_labels(ROWS)))
    assert len(found) == len(SCRIPT)


def test_the_net_hands_on_role_and_date_as_labels():
    labels = net.row_labels(ROWS)
    assert labels["x.answer"] == {"role": "context", "carrier_date": {"start": 400, "end": 403}}
    assert labels["x.scholar"] == {"role": "context", "carrier_date": "undated"}


def test_changing_a_shelf_role_changes_the_use_and_never_the_finding(db):
    moved = json.loads(json.dumps(ROWS))
    moved["answer.txt"][0]["role"] = "tradition"
    assert lens.lens_ids(db, moved, list(net.row_labels(moved))) == lens.lens_ids(db, ROWS, list(net.row_labels(ROWS)))
    reply = {**YES, "testimony": "quoted"}
    p = proposal(*PETILIAN[:3], {"from": 400, "to": 401})
    assert settle(db, p, reply).outcome == "evidence"
    assert settle(db, p, reply, rows=moved).outcome == "pass"


# What is it?

def test_direct_testimony_goes_forward_as_before(db):
    p = proposal("own.txt", "Tyconius", "the promise was given before the law", {"from": 380, "to": 385})
    d = settle(db, p, {**YES, "testimony": "own words"})
    assert d.outcome == "pass" and d.evidence["kind"] == "direct testimony"


def test_a_quotation_kept_by_an_opponent_is_found_quoted_and_names_its_carrier(db):
    d = settle(db, proposal(*PETILIAN), {**YES, "testimony": "quoted"})
    assert d.outcome == "evidence" and d.evidence["kind"] == "preserved quotation"
    assert d.evidence["speaker"] == "Petilian" and d.evidence["carrier"]["author"] == "augustine"
    assert d.evidence["own_words_survive"] is True


def test_an_opponents_paraphrase_is_kept_as_retold_and_never_as_a_quotation(db):
    p = proposal("retold.txt", "Augustine", "your people are driven out", {"from": 420, "to": 420},
                 setting={"said_by": "Donatists, as Augustine reports them"})
    d = settle(db, p, {**YES, "testimony": "retold"})
    assert d.outcome == "evidence" and d.evidence["kind"] == "reported testimony"
    assert d.evidence["attribution"] == "Donatists, as Augustine reports them"
    assert d.evidence["own_words_survive"] is False


@pytest.mark.parametrize("said, kind", [("charge", "accusation"), ("outside description", "outside observation"),
                                        ("own words", "outside author's own words")])
def test_an_opponents_words_are_an_outside_view_and_never_the_traditions_testimony(db, said, kind):
    p = proposal("charge.txt", "Augustine", "The Circumcellions rage with clubs", {"from": 400, "to": 412})
    d = settle(db, p, {**YES, "testimony": said}, rows=ROWS | {"charge.txt": [{**ROWS["charge.txt"][0], "voice_of": "latin",
               "documented_exchange": "confirmed"}]}, pairs=PAIR)
    assert d.outcome == "evidence" and d.evidence["kind"] == kind


def test_a_charge_put_in_the_accuseds_mouth_is_refused(db):
    p = proposal("charge.txt", "Petilian", "The Circumcellions rage with clubs", {"from": 400, "to": 412})
    assert settle(db, p, {**YES, "speaker_agrees": "no", "testimony": "charge"}).outcome == "fail_speaker"


@pytest.mark.parametrize("file, speaker, quote", [
    ("scholar.txt", "Monceaux", "to have been a skilful advocate"), ("doubt.txt", "The editor", "Here begins the passion of Marculus")])
def test_an_editor_or_scholar_is_a_lead_and_never_testimony_on_any_shelf(db, file, speaker, quote):
    d = settle(db, proposal(file, speaker, quote, {}), {**YES, "testimony": "editor or scholar"})
    assert d.outcome == "evidence" and d.evidence["kind"] == "scholarship"
    assert d.evidence["own_words_survive"] is False


def test_an_uncertain_speaker_is_kept_with_the_doubt_and_without_a_name(db):
    p = proposal("doubt.txt", "Marculus", "Isaac was led out to the soldiers", {"from": 347, "to": 347})
    d = settle(db, p, {**YES, "speaker_agrees": "no", "setting_agrees": "no", "testimony": "cannot tell", "note": "two accounts run together"})
    assert d.outcome == "evidence" and d.evidence["kind"] == "uncertain"
    assert d.evidence["speaker"] == "" and d.evidence["setting"] == {} and "two accounts" in d.evidence["doubt"]


def test_doubt_about_the_speaker_does_not_excuse_an_unsupported_claim(db):
    p = proposal("doubt.txt", "Marculus", "Isaac was led out to the soldiers", {})
    assert settle(db, p, {**YES, "claim_supported": "no", "testimony": "cannot tell"}).outcome == "fail_claim"


# Two dates, never one.

def test_a_later_book_may_keep_earlier_testimony(db):
    p = proposal("history.txt", "Melito", "the race of the pious is now persecuted", {"from": 170, "to": 177})
    d = settle(db, p, {**YES, "testimony": "quoted"})
    assert d.outcome == "evidence"
    assert d.evidence["testimony_years"] == {"from": 170, "to": 177}
    assert d.evidence["carrier"]["date"] == {"start": 325, "end": 325}


def test_testimony_younger_than_the_book_that_keeps_it_is_refused(db):
    p = proposal("history.txt", "Melito", "the race of the pious is now persecuted", {"from": 380, "to": 390})
    assert settle(db, p, {**YES, "testimony": "quoted"}).outcome == "fail_code"
    past = proposal("own.txt", "Tyconius", "the promise was given before the law", {"from": 385, "to": 418})
    assert settle(db, past, {**YES, "testimony": "own words"}).outcome == "fail_code"


def test_an_authors_own_words_carry_his_books_date(db):
    p = proposal("own.txt", "Tyconius", "the promise was given before the law", {"from": 320, "to": 330})
    d = settle(db, p, {**YES, "testimony": "own words"})
    assert d.outcome == "fail_dates"


def test_unknown_dates_are_reported_as_unknown_and_never_guessed(db):
    d = settle(db, proposal(*PETILIAN), {**YES, "testimony": "quoted"})
    assert d.evidence["testimony_years"] == "undated"
    assert settle(db, proposal("scholar.txt", "Monceaux", "a skilful advocate", {}),
                  {**YES, "testimony": "editor or scholar"}).evidence["carrier"]["date"] == "undated"
    broken = proposal(*PETILIAN[:3], {"from": 400})
    assert settle(db, broken, {**YES, "testimony": "quoted"}).outcome == "fail_code"


def test_the_writer_is_offered_no_window_as_the_date_of_an_undated_outside_book():
    assert cli.work_dates(ROWS["scholar.txt"][0], WINDOW) == {}
    assert cli.work_dates(ROWS["late.txt"][0], WINDOW) == {"from": 594, "to": 600}
    assert cli.work_dates(ROWS["own.txt"][0], WINDOW) == {"from": 380, "to": 385}
    assert cli.work_dates(ROWS["doubt.txt"][0], WINDOW) == {"from": 311, "to": 420}
    assert cli.work_dates({"role": "tradition", "date": {"start": 300, "end": 330}}, WINDOW) == {"from": 311, "to": 330}


# May a Representative use it?

def test_later_knowledge_is_found_by_a_researcher_and_refused_to_the_representative(db):
    p = proposal("late.txt", "Gregory", "the bishops met again under Gregory", {"from": 594, "to": 600})
    d = settle(db, p, {**YES, "testimony": "own words"})
    assert d.outcome == "evidence" and any("window" in why for why in d.evidence["representative"]["held_for"])


def test_an_opponents_book_stays_closed_until_the_pair_and_the_exchange_are_ruled(db):
    p, reply = proposal(*PETILIAN[:3], {"from": 400, "to": 401}), {**YES, "testimony": "quoted"}
    row = ROWS["answer.txt"][0]
    named = ROWS | {"answer.txt": [{**row, "voice_of": "latin"}]}
    ruled = ROWS | {"answer.txt": [{**row, "voice_of": "latin", "documented_exchange": "confirmed"}]}
    assert settle(db, p, reply).outcome == "evidence"
    assert settle(db, p, reply, rows=named).outcome == "evidence"
    assert settle(db, p, reply, rows=named, pairs=PAIR).outcome == "evidence"
    assert settle(db, p, reply, rows=ruled).outcome == "evidence"
    assert settle(db, p, reply, rows=ruled, pairs=PAIR).outcome == "pass"


def test_a_ruled_exchange_opens_only_the_worlds_own_people(db):
    ruled = ROWS | {"answer.txt": [{**ROWS["answer.txt"][0], "voice_of": "latin", "documented_exchange": "confirmed"}]}
    p = proposal("answer.txt", "Pilate", PETILIAN[2], {"from": 400, "to": 401})
    d = settle(db, p, {**YES, "testimony": "quoted"}, rows=ruled, pairs=PAIR)
    assert d.outcome == "evidence" and any("Pilate" in why for why in d.evidence["representative"]["held_for"])


def test_an_opponent_quoted_in_the_traditions_own_book_is_still_an_outsider(db):
    p = proposal("own.txt", "Augustine", "the promise was given before the law", {"from": 380, "to": 385})
    d = settle(db, p, {**YES, "testimony": "quoted"})
    assert d.outcome == "evidence" and any("outsider" in why for why in d.evidence["representative"]["held_for"])


@pytest.mark.parametrize("said", ["charge", "retold", "outside description"])
def test_a_traditions_own_writer_may_still_charge_retell_and_describe(db, said):
    p = proposal("own.txt", "Tyconius", "the promise was given before the law", {"from": 380, "to": 385})
    d = settle(db, p, {**YES, "testimony": said})
    assert d.outcome == "pass" and d.evidence["kind"] == gate.TESTIMONY[said] and d.evidence["own_words_survive"] is False


@pytest.mark.parametrize("name", ["Augustine of Hippo", "St. Augustine", "Optatus", "Emperor Constantine", "Macarius", "A Catholic bishop"])
def test_someone_quoted_in_the_traditions_own_book_must_be_known_as_its_own(name):
    rules = permission.rules_for("don")
    row = {"role": "tradition", "author": "tyconius", "date": {}}
    assert permission.held_for("quoted", name, {"from": 380, "to": 385}, row, rules)


@pytest.mark.parametrize("name", ["Petilian", "Donatus", "Tyconius"])
def test_a_worlds_own_people_are_known_when_quoted(name):
    row = {"role": "tradition", "author": "tyconius", "date": {}}
    assert permission.held_for("quoted", name, {"from": 380, "to": 385}, row, permission.rules_for("don")) == []


def test_a_date_earlier_than_the_book_rests_on_the_proposal_and_is_held(db):
    rows = ROWS | {"late.txt": [{**ROWS["late.txt"][0], "role": "tradition", "author": "petilian"}]}
    p = proposal("late.txt", "Petilian", "the bishops met again under Gregory", {"from": 347, "to": 347})
    d = settle(db, p, {**YES, "testimony": "quoted"}, rows=rows)
    assert d.outcome == "evidence" and any("earlier than the book" in why for why in d.evidence["representative"]["held_for"])


def test_a_worlds_real_figures_tell_its_people_from_its_opponents():
    own, outside = permission.people("don")
    assert {"Petilian", "Parmenian", "Tyconius"} <= own and {"Augustine", "Optatus Of Milevis"} <= outside


def test_undated_testimony_is_kept_and_not_given_to_a_representative(db):
    p = proposal("own.txt", "Tyconius", "the promise was given before the law", {})
    d = settle(db, p, {**YES, "testimony": "own words"})
    assert d.outcome == "evidence" and any("undated" in why for why in d.evidence["representative"]["held_for"])


# The reader's reply and the stages around it.

def test_nothing_is_settled_until_the_reader_names_the_kind_of_testimony(db):
    for reply in (YES, {**YES, "testimony": "probably his"}):
        with pytest.raises(ValueError):
            settle(db, proposal(*PETILIAN), reply)


def test_the_blind_reader_is_asked_what_kind_and_never_told_role_date_or_world(db):
    body = gate.reader_request(proposal(*PETILIAN), db, "R1", ROWS)
    assert all(kind in body["reply_format"]["testimony"] for kind in gate.TESTIMONY)
    flat = json.dumps({k: v for k, v in body.items() if k != "reply_format"})
    assert "context" not in flat and "x.answer" not in flat and "400" not in flat and '"don"' not in flat
    brief = gate.BRIEF.read_text(encoding="utf-8")
    assert all(f'"{kind}"' in brief for kind in gate.TESTIMONY)


def test_kept_evidence_reaches_the_final_file_and_is_not_counted_as_passed(tmp_path, db):
    p = proposal(*PETILIAN)
    d = settle(db, p, {**YES, "testimony": "quoted"})
    for name, data in (("picks.json", {"q": {"pick": p.passage_id}}), ("proposals.json", {"q": {"proposal": asdict(p), "checks": d.checks}}),
                       ("gate_decisions.json", {"q": asdict(d)})):
        (tmp_path / name).write_text(json.dumps(data), encoding="utf-8")
    cli.main(["final", "--out", str(tmp_path)])
    final = json.loads((tmp_path / "final.json").read_text())["q"]
    assert final["outcome"] == "evidence" and final["evidence"]["kind"] == "preserved quotation"


def test_every_passage_the_latin_pastoral_run_accepted_is_still_open_to_its_representative():
    folder = gate.REPO_ROOT / "Build/Ministry/Features/Passage-Finding/runs/lpc"
    accepted = [f["proposal"] for f in json.loads((folder / "final.json").read_text(encoding="utf-8")).values() if f["outcome"] == "pass"]
    rows, rules = lens.world_rows("lpc"), permission.rules_for("lpc")
    assert len(accepted) == 19
    for data in accepted:
        p = gate.Proposal.from_dict(data)
        assert gate._dates(p, rows).ok, p.proposal_id
        for kind in ("own words", "charge", "retold", "outside description"):
            assert permission.held_for(kind, p.speaker, p.years, gate.shelf_row(p, rows), rules) == [], (p.proposal_id, kind)


def test_the_stages_carry_kept_evidence_and_a_narrowed_claim_through_to_the_end(tmp_path, db, monkeypatch):
    rules = permission.Rules(window=WINDOW, census_id="donatism", pairs={}, figures=FIGURES)
    monkeypatch.setattr(cli, "_world", lambda world: (ROWS, WINDOW))
    monkeypatch.setattr(permission, "rules_for", lambda world: rules)
    kept = proposal(*PETILIAN, proposal_id="kept")
    wide = proposal("own.txt", "Tyconius", "the promise was given before the law", {"from": 380, "to": 385}, proposal_id="wide",
                    claim="The passage shows that Tyconius says the promise was given before the law in Africa.")
    entries = {p.proposal_id: {"proposal": asdict(p), "checks": [asdict(c) for c in gate.code_checks(p, db, ROWS, {})]} for p in (kept, wide)}
    (tmp_path / "proposals.json").write_text(json.dumps(entries), encoding="utf-8")
    (tmp_path / "picks.json").write_text(json.dumps({q: {"pick": "x"} for q in entries}), encoding="utf-8")

    def answer(stage, item, **reply):
        folder = tmp_path / stage / "replies"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{item}.json").write_text(json.dumps({"item_id": item, **reply}), encoding="utf-8")

    answer("gate", "kept", **YES, testimony="quoted")
    answer("gate", "wide", **{**YES, "claim_supported": "no"}, testimony="own words", unsupported_part="in Africa")
    cli.main(["narrow-export", "--db", str(db), "--out", str(tmp_path)])
    answer("narrow", "wide", claim="The passage shows that Tyconius says the promise was given before the law.", setting={"said_by": "Tyconius"})
    cli.main(["recheck-export", "--world", "don", "--db", str(db), "--out", str(tmp_path)])
    answer("recheck", "wide.n", **YES, testimony="own words")
    cli.main(["final", "--out", str(tmp_path)])
    final = json.loads((tmp_path / "final.json").read_text(encoding="utf-8"))
    assert (final["kept"]["outcome"], final["wide"]["outcome"], final["wide"]["narrowed"]) == ("evidence", "pass", True)


def test_the_search_is_given_the_whole_shelf_and_no_narrower_list():
    source = (gate.REPO_ROOT / "cic/engine/passage_finding/cli.py").read_text(encoding="utf-8")
    assert "window_rows" not in source


def test_a_proof_that_never_plants_false_testimony_does_not_unlock_the_gate(tmp_path):
    old = {"score": {"passed": True, "by_kind": {"wrong_speaker": {}, "misuse": {}}}, "gate_brief_sha256": gate.brief_digest(),
           "reader_model": proof.READER_MODEL}
    (tmp_path / "result.json").write_text(json.dumps(old))
    ok, why = proof.current(tmp_path / "result.json")
    assert not ok and "charge" in why


def test_a_proof_reply_without_a_kind_of_testimony_is_refused(tmp_path):
    (tmp_path / "truth.json").write_text(json.dumps({"G001": {"proposal": "p", "truth": "sound"}}))
    (tmp_path / "items.json").write_text(json.dumps({"world": "don"}))
    folder = tmp_path / "gate" / "replies"
    folder.mkdir(parents=True)
    (folder / "G001.json").write_text(json.dumps({"item_id": "G001", **YES}))
    with pytest.raises(SystemExit):
        cli.main(["proof-score", "--out", str(tmp_path)])
